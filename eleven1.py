import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [7,8,5,2,3]
y = [6,4,0,4,6]
plt.plot(x,y,color = "black")
cp = np.array([
    (3, 6),
    (5, 5),
    (7, 6)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
#ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("eleven-1")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()