import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [4.3,5.95,6.05,7.8]
y = [4,7,7,4]
plt.plot(x,y,color = "black")
control_points = [
    np.array([(4.3,4),(5,4),(4.8,3)]),
    np.array([(4.8,3),(6,3),(6,2)]),
    np.array([(6,2),(6,3),(7.3,3)]),
    np.array([(7.3,3),(7,4),(7.8,4)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-50")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()