import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

torch.manual_seed(0)
np.random.seed(0)

# ---------------- settings, change these ----------------
TEST = "TF250113"     # which test to use
SIDE = "Suction"      # Suction or Pressure
DT_SECONDS = 0.02      # time gap between snapshots (NOT in the dataset, just a guess)
WALL_MM = 2.0         # wall thickness in mm (NOT in the dataset, just a guess)
K_GUESS = 20.0        # conductivity W/mK, starting guess, the model adjusts it
RHO_CP = 4.0e6        # density * specific heat J/m3K (guess, steel like)
DT_SCALE = 2.0        # K, only used to scale the temperature for training
EPOCHS = 8000
# ---------------------------------------------------------

# load the cleaned data and keep one test and one side
df = pd.read_csv("backend/data/thermal_clean.csv")
df = df[(df["Test"] == TEST) & (df["Side"] == SIDE)].copy()

# snapshot number = order of repeated rows at the same position
df["snap"] = df.groupby("Source_Line").cumcount()
n_snap = int(df["snap"].max()) + 1
print(f"{TEST} {SIDE}: {len(df)} rows, {n_snap} snapshots, "
      f"{df['S_mm'].nunique()} positions")
if n_snap < 2:
    raise SystemExit("this test has only one snapshot, pick another test")

S_LEN = df["S_mm"].max() / 1000.0      # length of the surface in m
L = WALL_MM / 1000.0                   # wall thickness in m
T_END = (n_snap - 1) * DT_SECONDS      # total time in s
Tg = df["T01_K"].mean()                # hot gas temperature

# wall temperature rise compared to the first snapshot at the same position
# (this removes the sensor to sensor offset)
first = df[df["snap"] == 0].set_index("Source_Line")["Tw_in_K"]
df["rise"] = df["Tw_in_K"] - df["Source_Line"].map(first)
T0 = first.mean()                      # starting wall temperature

# heat transfer coefficient along the surface (average over snapshots)
h_tab = df.groupby("S_mm")["h_W_m2K"].mean().sort_index()
def h_of_s(s_scaled):
    return np.interp(s_scaled * S_LEN * 1000, h_tab.index.values, h_tab.values)
q_ref = h_tab.mean() * (Tg - T0)       # typical heat flux, used for scaling

# measured points: s, y = 0 (surface), t all scaled to 0..1
s_d = torch.tensor(df["S_mm"].values / 1000.0 / S_LEN, dtype=torch.float32).reshape(-1, 1)
y_d = torch.zeros_like(s_d)
t_d = torch.tensor(df["snap"].values / (n_snap - 1), dtype=torch.float32).reshape(-1, 1)
u_d = torch.tensor(df["rise"].values / DT_SCALE, dtype=torch.float32).reshape(-1, 1)
p_d = torch.cat([s_d, y_d, t_d], dim=1)

# network: (s, y, t) -> scaled temperature rise
class PINN(nn.Module):
    def __init__(self):
        super().__init__()
        layers, d_in = [], 3
        for _ in range(4):
            layers += [nn.Linear(d_in, 64), nn.Tanh()]
            d_in = 64
        layers.append(nn.Linear(64, 1))
        self.net = nn.Sequential(*layers)
        # conductivity is learned, log keeps it positive
        self.log_k = nn.Parameter(torch.log(torch.tensor(K_GUESS)))

    @property
    def k(self):
        return self.log_k.exp()

    def forward(self, p):
        return self.net(p)

# derivative helper
def d(out, inp):
    return torch.autograd.grad(out, inp, torch.ones_like(out), create_graph=True)[0]

# heat equation inside the wall: T_t = alpha * (T_ss + T_yy)
def pde_residual(model, p):
    p = p.clone().requires_grad_(True)
    u = model(p)
    g = d(u, p)                      # columns: s, y, t
    u_ss = d(g[:, 0:1], p)[:, 0:1]
    u_yy = d(g[:, 1:2], p)[:, 1:2]
    alpha = model.k / RHO_CP
    return g[:, 2:3] - T_END * alpha * (u_ss / S_LEN**2 + u_yy / L**2)

# hot surface (y = 0): heat from the gas = heat conducted into the wall
# -k * T_y = h * (Tg - T)
def surface_residual(model, p, h):
    p = p.clone().requires_grad_(True)
    u = model(p)
    u_y = d(u, p)[:, 1:2]
    T = T0 + DT_SCALE * u
    conducted = -model.k * DT_SCALE / L * u_y
    from_gas = h * (Tg - T)
    return (conducted - from_gas) / q_ref

model = PINN()
opt = torch.optim.Adam(model.parameters(), lr=1e-3)
mse = nn.MSELoss()

# random points where the physics is checked
p_f = torch.rand(4000, 3)

# surface points (y = 0) with the h value at their position
p_s = torch.rand(1000, 3); p_s[:, 1] = 0.0
h_s = torch.tensor(h_of_s(p_s[:, 0].numpy()), dtype=torch.float32).reshape(-1, 1)

# back wall (y = 1) is assumed insulated, so no heat flows through it
p_b = torch.rand(500, 3); p_b[:, 1] = 1.0
p_bg = p_b.clone().requires_grad_(True)

# start (t = 0): no temperature rise anywhere
p_i = torch.rand(500, 3); p_i[:, 2] = 0.0

for epoch in range(EPOCHS + 1):
    opt.zero_grad()
    l_pde = mse(pde_residual(model, p_f), torch.zeros(len(p_f), 1))
    l_surf = mse(surface_residual(model, p_s, h_s), torch.zeros(len(p_s), 1))
    u_b = model(p_bg)
    l_back = mse(d(u_b, p_bg)[:, 1:2], torch.zeros(len(p_b), 1))
    l_init = mse(model(p_i), torch.zeros(len(p_i), 1))
    l_data = mse(model(p_d), u_d)
    loss = l_pde + l_surf + l_back + 10 * l_init + 20 * l_data
    loss.backward()
    opt.step()
    if epoch % 500 == 0:
        rmse_K = (l_data.item() ** 0.5) * DT_SCALE
        print(f"epoch {epoch:5d} | total {loss.item():.5f} | pde {l_pde.item():.5f} | "
              f"surface {l_surf.item():.5f} | data rmse {rmse_K:.3f} K | k {model.k.item():.2f}")

# results
with torch.no_grad():
    pred_rise = model(p_d).numpy().flatten() * DT_SCALE
meas_rise = df["rise"].values
err = pred_rise - meas_rise
print("\n--- RESULT on the measured points ---")
print(f"rmse = {np.sqrt((err**2).mean()):.3f} K | mean abs error = {np.abs(err).mean():.3f} K")
print(f"measured rise: mean {meas_rise.mean():.2f} K, max {meas_rise.max():.2f} K")
print(f"learned conductivity k = {model.k.item():.2f} W/mK (start guess {K_GUESS})")

# physics check on new random points
p_new = torch.rand(3000, 3)
res = pde_residual(model, p_new).detach()
print(f"mean |heat equation residual| on 3000 new points = {res.abs().mean().item():.5f}")

# plots
fig, axs = plt.subplots(1, 3, figsize=(15, 4))

axs[0].scatter(meas_rise, pred_rise, s=8)
lim = [min(meas_rise.min(), pred_rise.min()), max(meas_rise.max(), pred_rise.max())]
axs[0].plot(lim, lim, "k--")
axs[0].set_xlabel("measured rise (K)"); axs[0].set_ylabel("predicted rise (K)")
axs[0].set_title("measured vs predicted")

pos = np.sort(df["S_mm"].unique())
for sel, color in zip([pos[len(pos) // 4], pos[len(pos) // 2], pos[3 * len(pos) // 4]],
                      ["tab:blue", "tab:green", "tab:red"]):
    sub = df[df["S_mm"] == sel].sort_values("snap")
    tt = np.linspace(0, 1, 50)
    pts = torch.tensor(np.stack([np.full(50, sel / 1000.0 / S_LEN), np.zeros(50), tt], axis=1),
                       dtype=torch.float32)
    with torch.no_grad():
        line = model(pts).numpy().flatten() * DT_SCALE
    axs[1].plot(sub["snap"] * DT_SECONDS, sub["rise"], "o", color=color)
    axs[1].plot(tt * T_END, line, "-", color=color, label=f"S = {sel:.1f} mm")
axs[1].set_xlabel("time (s)"); axs[1].set_ylabel("surface temperature rise (K)")
axs[1].set_title("surface temperature over time"); axs[1].legend()

ss, yy = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 1, 40))
pts = torch.tensor(np.stack([ss.flatten(), yy.flatten(), np.ones(ss.size)], axis=1),
                   dtype=torch.float32)
with torch.no_grad():
    field = model(pts).numpy().reshape(ss.shape) * DT_SCALE
im = axs[2].imshow(field, origin="lower", aspect="auto", cmap="jet",
                   extent=[0, S_LEN * 1000, 0, WALL_MM])
axs[2].set_xlabel("S along surface (mm)"); axs[2].set_ylabel("depth into wall (mm)")
axs[2].set_title("temperature rise in the wall at the last snapshot")
fig.colorbar(im, ax=axs[2], label="K")

plt.tight_layout()
plt.savefig("pinn2d_result.png")
plt.close()
print("saved pinn2d_result.png")