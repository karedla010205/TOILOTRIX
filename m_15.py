import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(2,4),(2,3),(2.5,3.5)]),
    np.array([(2.5,3.5),(2.5,2.5),(3,3)]),
    np.array([(3,3),(2.5,2),(4,3),(4.5,1)]),
    np.array([(2,4),(5,5),(4.5,1)]),
    np.array([(8,4),(8,3),(7.5,3.5)]),
    np.array([(7.5,3.5),(7.8,2.5),(7,3)]),
    np.array([(7,3),(7.5,2),(5,2.5),(5,1)]),
    np.array([(5,1),(5,5),(8,4)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-15")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()