import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(2,4),(3,4),(3,3)]),
    np.array([(3,3),(4,3),(4,1.8)]),
    np.array([(4,1.8),(4,3),(5,3)]),
    np.array([(5,3),(5,4),(6,4)]),
    np.array([(2,4),(1.5,6),(4,9),(7,6),(6,4)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-17")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()