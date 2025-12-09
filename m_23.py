import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(1.5,5),(2,5),(2,4)]),
    np.array([(2,4),(3,4),(3,3)]),
    np.array([(3,3),(4,3),(4,2)]),
    np.array([(4,2),(4.5,2.5),(5,2)]),
    np.array([(5,2),(5.5,2.5),(6,2)]),
    np.array([(6,2),(6,3),(7,3)]),
    np.array([(7,3),(7,4),(8,4)]),
    np.array([(8,4),(8,5),(8.5,5)]),
    np.array([(3,3),(5,7),(7,3)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-23")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()