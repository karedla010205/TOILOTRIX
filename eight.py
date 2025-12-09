import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
cp = np.array([
    (4, 5),
    (2, 2),
    (3, 1)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (4, 5),
    (6, 2),
    (5, 1)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (3, 1),
    (4, 0.5),
    (5, 1)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("water drop")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()