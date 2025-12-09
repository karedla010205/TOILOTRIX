import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [3.5,4,7,7.5]
y = [4,2,2,4]
plt.plot(x,y,color = "black")
control_points = [
    np.array([(3.5,4),(5,4),(4,6),(5.5,7),(7,6),(6,4),(7.5,4)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-32")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()