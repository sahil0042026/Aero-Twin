import torch, torch.nn as nn, numpy as np
import matplotlib.pyplot as plt

torch.manual_seed(0)
PI = np.pi
TRUE_ALPHA = 0.1
LEARN_ALPHA = True          # True = inverse problem (discover alpha from data)

# Brain: input (x, y, z, t) -> temperature
class PINN(nn.Module):
    def __init__(self):
        super().__init__()
        layers, d = [], 4
        for _ in range(4):
            layers += [nn.Linear(d, 64), nn.Tanh()]; d = 64
        layers.append(nn.Linear(64, 1))
        self.net = nn.Sequential(*layers)
        # alpha is a trainable number (starts at a wrong guess of 0.05)
        self.log_alpha = nn.Parameter(torch.log(torch.tensor(0.05)), requires_grad=LEARN_ALPHA)
    @property
    def alpha(self):
        return self.log_alpha.exp() if LEARN_ALPHA else torch.tensor(TRUE_ALPHA)
    def forward(self, p):
        return self.net(p)

def d(out, inp):
    return torch.autograd.grad(out, inp, torch.ones_like(out), create_graph=True)[0]

# Teacher: heat equation u_t = alpha * (u_xx + u_yy + u_zz)
def residual(model, p):
    p = p.clone().requires_grad_(True)
    u = model(p)
    g = d(u, p)
    lap = 0
    for i in range(3):
        lap = lap + d(g[:, i:i+1], p)[:, i:i+1]
    return g[:, 3:4] - model.alpha * lap

# Exact solution (cube with 0 on all faces), used only to make mock data and to check
def exact(p):
    x, y, z, t = p[:, 0:1], p[:, 1:2], p[:, 2:3], p[:, 3:4]
    return torch.exp(-TRUE_ALPHA * 3 * PI**2 * t) * torch.sin(PI*x) * torch.sin(PI*y) * torch.sin(PI*z)

model = PINN()
opt = torch.optim.Adam(model.parameters(), lr=1e-3)
mse = nn.MSELoss()

# Collocation points: random spots where physics is checked
p_f = torch.rand(4000, 4)

# Initial condition (t = 0)
p_i = torch.rand(500, 4); p_i[:, 3] = 0
u_i = exact(p_i)

# Boundary: all 6 faces of the cube stay at 0
p_b = torch.rand(900, 4)
for k in range(3):
    chunk = p_b[k*300:(k+1)*300]
    chunk[:150, k] = 0.0
    chunk[150:, k] = 1.0

# Mock sensor data: only 60 noisy readings
p_s = torch.rand(60, 4)
u_s = exact(p_s) + 0.01 * torch.randn(60, 1)

for epoch in range(6001):
    opt.zero_grad()
    l_phys = mse(residual(model, p_f), torch.zeros(len(p_f), 1))
    l_init = mse(model(p_i), u_i)
    l_bound = mse(model(p_b), torch.zeros(len(p_b), 1))
    l_data = mse(model(p_s), u_s)
    loss = l_phys + l_init + l_bound + l_data
    loss.backward(); opt.step()
    if epoch % 500 == 0:
        print(f"epoch {epoch:5d} | total {loss.item():.6f} | physics {l_phys.item():.6f} | "
              f"data {l_data.item():.6f} | alpha {model.alpha.item():.4f}")

# PHYSICS AUDIT on brand-new random points the model never saw
p_new = torch.rand(5000, 4)
res = residual(model, p_new).detach()
print("\n--- PHYSICS AUDIT (5000 unseen points) ---")
print(f"mean |heat equation residual| = {res.abs().mean().item():.6f}")
with torch.no_grad():
    err = (model(p_new) - exact(p_new)).abs()
print(f"max error vs exact = {err.max().item():.5f} | mean error = {err.mean().item():.5f}")
print(f"learned alpha = {model.alpha.item():.4f} (true = {TRUE_ALPHA})")

# Plot: slice through the middle of the cube (z = 0.5) at 3 times
xs = torch.linspace(0, 1, 50)
X, Y = torch.meshgrid(xs, xs, indexing="ij")
fig, axs = plt.subplots(1, 3, figsize=(12, 3.5))
for ax, tv in zip(axs, [0.0, 0.5, 1.0]):
    pts = torch.stack([X.flatten(), Y.flatten(), torch.full_like(X.flatten(), 0.5),
                       torch.full_like(X.flatten(), tv)], dim=1)
    with torch.no_grad():
        U = model(pts).reshape(50, 50).numpy()
    im = ax.imshow(U.T, origin="lower", extent=[0, 1, 0, 1], cmap="jet", vmin=0, vmax=1)
    ax.set_title(f"t = {tv}"); ax.set_xlabel("x"); ax.set_ylabel("y")
fig.colorbar(im, ax=axs.tolist(), label="temperature")
plt.savefig("heat3d_result.png"); plt.show()