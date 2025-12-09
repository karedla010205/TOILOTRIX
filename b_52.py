import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
c = [4.9,5.2]
s = [8,8]
#plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
control_points = [
    # np.array([(3.25,5),(4,4),(4,2)]),
    # np.array([(6.5,2),(6.5,4),(7,5)]),
    np.array([(4.9,8),(4.5,6),(3,5)]),
    np.array([(5.2,8),(5.5,6),(7,5)]),
    np.array([(3,5),(4.5,4.5),(5,2)]),
    np.array([(5,2),(5.5,4.5),(7,5)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-52")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()