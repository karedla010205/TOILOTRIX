import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [4,5,7,8]
y = [8,2,2,8]
plt.plot(x,y,color = "black")
cp = np.array([
    (4, 8),
    (6, 7),
    (8, 8)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')

plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-12")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()