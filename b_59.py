import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(5,1),(4,2),(3,2)]),
    np.array([(5,1),(6,2),(7,2)]),
    np.array([(3.5,7),(5,6),(6.5,7)]),
    np.array([(3,2),(4,4),(3.5,7)]),
    np.array([(7,2),(6,4),(6.5,7)]),
    np.array([(3.9,1.8),(5,4),(4.8,6.5)]),
    np.array([(5.1,6.5),(5,4),(6,1.8)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-59")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()