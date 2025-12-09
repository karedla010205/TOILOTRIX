import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(1,3),(2,3),(2,4)]),
    np.array([(2,4),(3,4),(3,5)]),
    np.array([(3,5),(4,5),(4,6)]),
    np.array([(4,6),(4.5,5.5),(5,6)]),
    np.array([(5,6),(5.5,5.5),(6,6)]),
    np.array([(6,6),(6,5),(7,5)]),
    np.array([(7,5),(7,4),(8,4)]),
    np.array([(8,4),(8,3),(9,3)]),
    np.array([(3,5),(5,2),(7,5)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-22")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()