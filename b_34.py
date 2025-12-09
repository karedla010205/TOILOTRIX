import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(4,4),(3,4),(3.5,1),(5,1.8),(5,1)]),
    np.array([(6,4),(7,4),(6.5,1),(5,1.8),(5,1)]),
    np.array([(4,4),(4,5),(4.5,5)]),
    np.array([(6,4),(6,5),(5.5,5)]),
    np.array([(4.5,5),(4.2,6),(5,6.5)]),
    np.array([(5.5,5),(5.8,6),(5,6.5)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-34")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()