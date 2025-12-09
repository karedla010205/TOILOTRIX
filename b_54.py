import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [4.9,5]
y = [8,8]
plt.plot(x,y,color = "black")
control_points = [
    np.array([(4.9,8),(5,7),(2,6),(2,4),(5,3),(5,2)]),
    np.array([(5,8),(5,7),(8,6),(8,4),(5,3),(5,2)]),
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-54")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()