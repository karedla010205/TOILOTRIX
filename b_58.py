import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import BPoly
fig, ax = plt.subplots(figsize=(5, 5))
control_points = [
    np.array([
        (3, 2),
        (5, 1.5),
        (7, 2)
    ]),
    np.array([
        (3, 2),
        (2.8, 3),
        (3.2, 4),
        (2.7, 5),
        (3.4, 6),
        (3.1, 7)
    ]),
    np.array([
        (3.1, 7),
        (4, 7.5),
        (5, 8),
        (6, 7.5),
        (6.9, 7)
    ]),
    np.array([
        (6.9, 7),
        (7.6, 6),
        (7.2, 5),
        (7.7, 4),
        (7.3, 3),
        (7, 2)
    ])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])  
    x = np.linspace(0, 1, 200)
    p = curve(x)
    ax.plot(p[:, 0], p[:, 1], color='black', linewidth=1.8)
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-57")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()