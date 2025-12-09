import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [0.5,5]
y = [2,2]
c = [7,9]
s = [2,2]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
control_points = [
    np.array([(5,2),(5,3),(6,4),(7,3),(7,2)]),
    np.array([(0.5,2),(0.5,6),(5,10),(9,6),(9,2)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("pattern-2")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()