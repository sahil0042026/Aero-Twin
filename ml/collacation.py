import json
import numpy as np

# Ye values bilkul bladeGeometry.js ke defaults jaisi honi chahiye
SPAN, ROOT, TIP = 4.0, 1.2, 0.6
TWIST_DEG = 35.0
THICK, CAMBER = 0.12, 0.06
SWEEP, LEAN = 0.5, 0.35
T_MAX = 10.0

rng = np.random.default_rng(42)   # seed fix, taaki har baar same points aaye


def blade_point(s, x, f):
    """
    s: span fraction  (0 = root, 1 = tip)
    x: chord fraction (0 = leading edge, 1 = trailing edge)
    f: -1 .. +1  (-1 = neeche ki surface, +1 = upar ki surface, beech ke values = andar)
    """
    yt = 5 * THICK * (0.2969 * np.sqrt(x) - 0.1260 * x
                      - 0.3516 * x**2 + 0.2843 * x**3 - 0.1015 * x**4)
    yc = 4 * CAMBER * x * (1 - x)
    y = yc + f * yt

    chord = ROOT + (TIP - ROOT) * s
    tw = -np.radians(TWIST_DEG) * s
    px = (x - 0.3) * chord
    pz = y * chord

    X = px * np.cos(tw) - pz * np.sin(tw) + SWEEP * s**2
    Y = s * SPAN
    Z = px * np.sin(tw) + pz * np.cos(tw) + LEAN * s**2
    return np.stack([X, Y, Z], axis=1)


def sample(n, f_fixed=None, s_fixed=None):
    s = rng.random(n) if s_fixed is None else np.full(n, s_fixed)
    x = rng.random(n)
    f = rng.uniform(-1, 1, n) if f_fixed is None else np.full(n, f_fixed)
    return blade_point(s, x, f)

def with_time(pts, t=None):
    n = len(pts)
    tt = rng.uniform(0, T_MAX, (n, 1)) if t is None else np.full((n, 1), t)
    return np.hstack([pts, tt])          # columns: x, y, z, t


# 1) Interior points: yahan heat equation lagegi (sabse zyada)
interior = with_time(sample(20000))

# 2) Boundary points: blade ki surface par (boundary condition ke liye)
upper = with_time(sample(2000, f_fixed=+1))
lower = with_time(sample(2000, f_fixed=-1))
tip   = with_time(sample(500, s_fixed=1.0))
root  = with_time(sample(500, s_fixed=0.0))
boundary = np.vstack([upper, lower, tip, root])

# 3) Initial points: t = 0 par (initial condition ke liye)
initial = with_time(sample(2000), t=0.0)

np.savez("collocation.npz", interior=interior, boundary=boundary, initial=initial)

# UI preview ke liye sirf 5000 interior points (x, y, z) JSON mein
def preview(arr, n):
    idx = rng.choice(len(arr), min(n, len(arr)), replace=False)
    return arr[idx, :3].round(4).tolist()

with open("collocation.json", "w") as fh:
    json.dump({
        "interior": preview(interior, 3000),
        "boundary": preview(boundary, 3000),
    }, fh)

print("interior:", interior.shape)
print("boundary:", boundary.shape)
print("initial :", initial.shape)


import numpy as np
import matplotlib.pyplot as plt

d = np.load("collocation.npz")["interior"][:3000]
fig = plt.figure()
ax = fig.add_subplot(projection="3d")
ax.scatter(d[:, 0], d[:, 2], d[:, 1], s=1)
ax.set_xlabel("x"); ax.set_ylabel("z"); ax.set_zlabel("y (span)")
plt.show()