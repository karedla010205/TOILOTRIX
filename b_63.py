import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [4,7]
y = [2,2]
c = [4,7]
s = [6,6]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
control_points = [
    np.array([(4,6),(2.5,6),(4,2)]),
    np.array([(7,6),(8.5,6),(7,2)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-63")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()