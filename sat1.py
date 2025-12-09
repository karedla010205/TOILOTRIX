import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [0.5,8,5.5,5.8,5]
y = [0.5,0.5,3,4,4]
c = [1,8,8,1,1]
s = [9.5,9.5,9,9,9.5]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
control_points = [
    np.array([(0.5,7),(4,7),(4,4),(5,4)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("pattern-1 ")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()