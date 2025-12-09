import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
     np.array([(5,8),(4,6),(3,6)]),
     np.array([(5,8),(6,6),(7,6)]),
     np.array([(3,6),(2.5,3.5),(5,4.5),(5,3.5)]),
     np.array([(5,3.5),(5,4.5),(7.5,4),(7,6)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-37")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()