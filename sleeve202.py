import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
plt.text(4,4,"sleeve",color = "red",fontsize=12)
control_points = [
    np.array([(2,2),(10,2)]),
    np.array([(1,4),(3,4),(5,4),(6,10),(8,4),(9,4),(11,4)]),
    np.array([(1,4),(2,3.3),(2,2)]),
    np.array([(11,4),(10,3.3),(10,2)])
    
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("sleeve")
plt.xlim(0,12)
plt.ylim(0,12)
plt.grid(True)
plt.show()