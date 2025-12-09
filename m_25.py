import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [1,2,6,7]
y = [4,2,2,4]
plt.plot(x,y,color = 'black')
cp = np.array([
    (1, 4),
    (1, 5),
    (2, 5)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (2, 5),
    (2, 6),
    (3, 5.7)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (3, 5.7),
    (3.2, 6.8),
    (4, 6)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (7, 4),
    (7, 5),
    (6, 5)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (6, 5),
    (6, 6),
    (5, 5.7)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (5, 5.7),
    (4.8, 6.8),
    (4, 6)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-25")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()