import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [0.5,0.7]
y = [2,4.5]
c = [5,7,7.2,6.2,6]
s = [1.5,2,5,5,1.8]
c1 = [3.75,5,5,3.75,3.75]
s1 = [9.5,9.5,9.2,9.2,9.5]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
plt.plot(c1,s1,color = "black")
control_points = [
    np.array([(2,6),(4,5),(4,1.8)]),
    np.array([(0.7,4.5),(2,4.5),(2,6)]),
    np.array([(0.5,2),(1.5,1.5),(1.8,0),(3,1.5),(4,1.8)]),
    np.array([(3.5,5.5),(5.5,4.5),(5,1.5)]),
    np.array([(3.5,5.5),(4,7),(3.75,9.5)]),
    np.array([(5,9.5),(5,5),(6.2,5)]),
    np.array([(0.6,3.5),(2,3.8),(3.8,3.5)]),
    np.array([(0.6,3.3),(2,2.3),(3.85,3.3)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("pattern-7")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()