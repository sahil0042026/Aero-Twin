import json
import numpy as np

pts = np.array(json.load(open("blade_vertices.json")))   # (N, 3)
s = pts[:, 1] / 4.0                                      # span fraction (Y / span)

times = np.linspace(0, 10, 51)                           # 0.2 sec ke steps
T = []
for t in times:
    front = 0.1 + 1.3 * (t / 10)
    v = np.clip(1 - (1 - s) / front, 0.03, 1)            # tip se garmi phailti hai
    T.append(v.round(3).tolist())

json.dump({"times": times.tolist(), "T": T}, open("predictions.json", "w"))
print("vertices:", len(pts), " time steps:", len(times))