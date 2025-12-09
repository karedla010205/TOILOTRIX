import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [3.5,5,6.5]
y = [4,7,4]
plt.plot(x,y,color = "black")
control_points = [
    np.array([(3.5,4),(3,3),(4,3)]),
    np.array([(6.5,4),(7,3),(6,3)]),
    np.array([(4,3),(4,2),(5,1),(6,2),(6,3)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-73")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()