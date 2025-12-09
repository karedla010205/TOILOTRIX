import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
# x = [4.9,5]
# y = [8,8]
# plt.plot(x,y,color = "black")
control_points = [
    np.array([(3,6),(4,5.7),(5,6)]),
    np.array([(5,6),(6,5.7),(7,6)]),
    np.array([(3,6),(3,5.2),(2.6,5)]),
    np.array([(2.6,5),(3.5,4.5),(2,2),(4.5,3.5),(5,2)]),
    np.array([(7,6),(6.9,5.2),(7.3,5)]),
    np.array([(5,2),(5,3.3),(8.5,2),(6.3,4.8),(7.3,5)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-55")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()