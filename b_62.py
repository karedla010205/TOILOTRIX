import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [4.9,4]
y = [4,2]
c = [5.1,6]
s = [4,2]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
control_points = [
    np.array([(4,2),(5,0.8),(6,2)]),
    np.array([(5.1,4),(6.5,4),(7,5.5)]),
    np.array([(4.9,4),(3,4),(2.8,5.5)]),
    np.array([(2.8,5.5),(3,5.8),(3.2,5.6)]),
    np.array([(3.2,5.6),(3.5,6),(3.9,5.7)]),
    np.array([(3.9,5.7),(4.2,6),(4.6,5.7)]),
    np.array([(4.6,5.7),(5,6),(5.3,5.7)]),
    np.array([(5.3,5.7),(5.7,6),(6,5.7)]),
    np.array([(6,5.7),(6.3,6),(6.6,5.7)]),
    np.array([(6.6,5.7),(7,5.7),(7,5.5)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-62")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()