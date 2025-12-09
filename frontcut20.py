import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [1.8,2]
y = [3,9.5]
c = [9,9,10.5,10.5]
s = [3.2,7,7,3.8]
c1 = [5,7,7.1,5]
s1 = [13,12.8,12.4,12.6]
plt.text(4, 6,"frontcut",color = "red",fontsize=12)
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
plt.plot(c1,s1,color = "black")
control_points = [
    np.array([(2,9.5),(4.8,10.3),(5,13)]),
    np.array([(7.1,12.4),(6,7),(9,7)]),
    np.array([(1.8,3),(4,0),(5.5,0),(7,2.5),(10.5,3.8)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("frontcut")
plt.xlim(0,15)
plt.ylim(0,15)
plt.grid(True)
plt.show()