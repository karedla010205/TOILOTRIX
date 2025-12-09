import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
    np.array([(0,2),(5,1.5),(10,2)]),
    np.array([(5,1.8),(4.5,5),(5,6)]),
    np.array([(5,1.8),(5.5,4.5),(5,6)]),
    np.array([(5.2,1.8),(5.5,4.5),(6.2,5)]),
    np.array([(5.2,1.8),(6.3,3.5),(6.2,5)]),
    np.array([(4.7,1.8),(4.8,4),(4,5)]),
    np.array([(4.7,1.8),(3.8,4),(4,5)]),
    np.array([(5.5,1.8),(6.5,3.2),(7,3)]),
    np.array([(5.5,1.8),(6.5,2),(7,3)]),
    np.array([(4.5,1.8),(3.8,3),(3,3)]),
    np.array([(4.5,1.8),(3.3,2.3),(3,3)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-20")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()