import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [2.1,2.3,2.5,2.7,2.9,3.1,3.3,3.5,3.7,3.9,4.1,4.3,4.5,4.7,4.9,5.1,5.3,5.5,5.7]
y = [6.2,5.7,6.2,5.7,6.2,5.7,6.2,5.7,6.2,5.7,6.2,5.7,6.2,5.7,6.2,5.7,6.2,5.7,6.2]
plt.plot(x,y,color = "black")
control_points = [
    np.array([(2.1,6.2),(2,3),(4,2)]),
    np.array([(4,2),(6,3),(5.7,6.2)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-66")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()