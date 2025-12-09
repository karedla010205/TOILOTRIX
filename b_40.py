import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
control_points = [
     np.array([(4,2),(5.8,1),(7.5,2)]),
     np.array([(4,2),(3.8,3),(4.5,3.5)]),
     np.array([(4.5,3.5),(4,4.5),(5,5)]),
     np.array([(5,5),(4.5,6.5),(5.8,6.7)]),
     np.array([(7.5,2),(7.5,3),(7,3.5)]),
     np.array([(7,3.5),(7.5,4.5),(6.5,5)]),
     np.array([(6.5,5),(7,6.5),(5.8,6.7)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-40")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()