import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(5,5.8),(3,7.5),(2,3.5),(4,5),(5,2.2)]),
    np.array([(5,5.8),(7.5,7.5),(7.5,3),(6,5),(5,2.2)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-27")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()