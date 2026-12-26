import torch
import torch.nn as nn
import numpy as np
import matplotlib.pyplot as plt

torch.manual_seed(0)

# 1) The material value: how fast heat spreads
ALPHA = 0.1

# 2) The brain: input (x, t) -> output temperature u
class PINN(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(2, 32), nn.Tanh(),
            nn.Linear(32, 32), nn.Tanh(),
            nn.Linear(32, 32), nn.Tanh(),
            nn.Linear(32, 1),
        )

    def forward(self, x, t):
        return self.net(torch.cat([x, t], dim=1))

# 3) The physics teacher: heat equation  u_t = ALPHA * u_xx
def physics_residual(model, x, t):
    x.requires_grad_(True)
    t.requires_grad_(True)
    u = model(x, t)
    u_t = torch.autograd.grad(u, t, torch.ones_like(u), create_graph=True)[0]
    u_x = torch.autograd.grad(u, x, torch.ones_like(u), create_graph=True)[0]
    u_xx = torch.autograd.grad(u_x, x, torch.ones_like(u_x), create_graph=True)[0]
    return u_t - ALPHA * u_xx   # should be 0 if physics is obeyed

model = PINN()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
mse = nn.MSELoss()

# 4) Collocation points: random spots where we check the physics
x_f = torch.rand(2000, 1)
t_f = torch.rand(2000, 1)

# 5) Starting condition (t = 0): u = sin(pi * x)
x_i = torch.rand(200, 1)
t_i = torch.zeros(200, 1)
u_i = torch.sin(np.pi * x_i)

# 6) Boundary condition: both ends of the rod stay at 0
t_b = torch.rand(200, 1)
x_b0 = torch.zeros(200, 1)
x_b1 = torch.ones(200, 1)

# 7) Training loop
for epoch in range(5001):
    optimizer.zero_grad()
    loss_physics = mse(physics_residual(model, x_f, t_f), torch.zeros_like(x_f))
    loss_initial = mse(model(x_i, t_i), u_i)
    loss_boundary = mse(model(x_b0, t_b), torch.zeros_like(t_b)) + \
                    mse(model(x_b1, t_b), torch.zeros_like(t_b))
    loss = loss_physics + loss_initial + loss_boundary
    loss.backward()
    optimizer.step()
    if epoch % 500 == 0:
        print(f"epoch {epoch:5d} | total {loss.item():.6f} | physics {loss_physics.item():.6f} "
              f"| initial {loss_initial.item():.6f} | boundary {loss_boundary.item():.6f}")

# 8) Check against the exact answer: u = exp(-ALPHA*pi^2*t) * sin(pi*x)
x_test = torch.linspace(0, 1, 100).reshape(-1, 1)
plt.figure(figsize=(7, 4))
for t_val, color in [(0.0, "blue"), (0.5, "green"), (1.0, "red")]:
    t_test = torch.full_like(x_test, t_val)
    with torch.no_grad():
        pred = model(x_test, t_test).numpy()
    exact = np.exp(-ALPHA * np.pi**2 * t_val) * np.sin(np.pi * x_test.numpy())
    plt.plot(x_test, exact, color=color, linestyle="--", label=f"exact t={t_val}")
    plt.plot(x_test, pred, color=color, label=f"PINN t={t_val}")
    print(f"t={t_val}: max error = {np.abs(pred - exact).max():.5f}")

plt.xlabel("position x"); plt.ylabel("temperature u")
plt.title("1D heat rod: PINN vs exact"); plt.legend()
plt.savefig("heat_rod_result.png")
plt.show()