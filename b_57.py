import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(3,2),(5.5,1.5),(7.5,2)]),
    np.array([(3,2),(3.3,2),(3.5,2.8)]),
    np.array([(3.5,2.8),(4,3),(4,3.7)]),
    np.array([(4,3.7),(4.4,4),(4.4,4.5)]),
    np.array([(4.4,4.5),(4.9,5),(4.8,5.3)]),
    np.array([(4.8,5.3),(5.3,5.5),(5.2,6.2)]),
    np.array([(5.2,6.2),(5.5,6.3),(5.5,6.8)]),
    np.array([(5.5,6.8),(5.5,6.3),(5.8,6.2)]),
    np.array([(7.5,2),(6.9,2.3),(7,2.8)]),
    np.array([(7,2.8),(6.7,3),(6.8,3.6)]),
    np.array([(6.8,3.6),(6.2,3.7),(6.3,4.4)]),
    np.array([(5.8,6.2),(5.6,5.5),(6,5.2)]),
    np.array([(6,5.2),(6,4.3),(6.3,4.4)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-57")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()
