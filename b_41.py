import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [3.9,3.7]
y = [6,3]
c = [7,7.2]
s = [6,3]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
control_points = [
    np.array([(3.7,3),(3.5,1),(5,1),(7.5,1),(7.2,3)]),
    np.array([(3.9,6),(5.5,5),(7,6)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-41")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()