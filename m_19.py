import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [2,2]
y = [6,2]
c = [6,6]
s = [6,2]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
cp = np.array([
    (2,6),
    (4,4),
    (2,2)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (6, 6),
    (4, 4),
    (6, 2)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')

plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-19")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()