import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(3,6),(3,4),(3,2),(5,3),(8,2),(7,5),(7,6)]),
    np.array([(3,6),(3.3,6.1),(3.3,6.5)]),
    np.array([(3.3,6.5),(3.7,6),(4,6.5)]),
    np.array([(4,6.5),(4.3,6),(4.7,6.5)]),
    np.array([(4.7,6.5),(5,6),(5.4,6.5)]),
    np.array([(5.4,6.5),(5.8,6),(6.1,6.5)]),
    np.array([(6.1,6.5),(6.3,6),(6.7,6.5)]),
    np.array([(6.7,6.5),(6.7,6),(7,6)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-61")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()