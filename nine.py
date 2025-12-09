import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
cp = np.array([
    (5, 6),
    (3, 3),
    (5, 0)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (5, 6),
    (7, 3),
    (5, 0)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("nine")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()