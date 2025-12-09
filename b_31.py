import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(5,8),(4,6),(3,6)]),
    np.array([(5,8),(6,6),(7,6)]),
    np.array([(3,6),(4,5.2),(3.3,4.3)]),
    np.array([(3.3,4.3),(4.2,4.2),(4,3)]),
    np.array([(4,3),(5,2.8),(5,1.5)]),
    np.array([(5,1.5),(5,2.8),(6,3)]),
    np.array([(6,3),(5.8,4.2),(6.8,4.3)]),
    np.array([(6.8,4.3),(6,5),(7,6)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-31")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()