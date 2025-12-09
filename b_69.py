import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [2.8,2.5]
y = [5,6.3]
c = [5.2,5.5]
s = [5,6.3]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
control_points = [
    np.array([(2,4),(2,3),(2,2),(4,1),(6,2),(6,3),(6,4)]),
    np.array([(2,4),(2,4.5),(2.8,5)]),
    np.array([(6,4),(5.7,5),(5.2,5)]),
    np.array([(4,7.5),(3.8,6),(2.5,6.3)]),
    np.array([(4,7.5),(4.2,6),(5.5,6.3)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-69")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()