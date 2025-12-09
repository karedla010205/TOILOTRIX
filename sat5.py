import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [1,1]
y = [2,6]
c = [2,2,3.5,3.5,6.5]
s = [11,14,14,10.8,10]
c1 = [8,12,13.5,13.7,12,11.9]
s1 = [0.5,2,2,6,6,1.8]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
plt.plot(c1,s1,color = "black")
control_points = [
    np.array([(1,6),(4,6),(2,11)]),
    np.array([(4,1),(3.5,6),(6.3,7)]),
    np.array([(1,2),(3.5,0.5),(4,1)]),
    np.array([(6.3,7),(6,8),(6.5,10)]),
    np.array([(8,0.5),(9,2),(5,6),(10.5,8)]),
    np.array([(10.5,8),(10,6),(12,6)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("pattern-6")
plt.xlim(0,15)
plt.ylim(0,15)
plt.grid(True)
plt.show()