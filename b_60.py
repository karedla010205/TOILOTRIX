import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [3.5,6.5]
y = [6,6]
c = [3,2.8]
s = [5.3,2.8]
c1 = [6.8,7]
s1 = [5.3,2.8]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
plt.plot(c1,s1,color = "black")
control_points = [
    np.array([(2.8,2.8),(3,2),(5,1),(7,2),(7,2.8)]),
    np.array([(3.5,6),(3.1,6),(3,5.3)]),
    np.array([(6.5,6),(6.8,6),(6.8,5.3)]),
    # np.array([(5.2,8),(5.5,6),(7,5)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-60")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()