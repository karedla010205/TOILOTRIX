import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [0.8,1.5,1.5,5,5,3]
y = [2,6,13,13,12.5,12.5]
c1 = [8,12,13,13,12,12]
s1 = [0.5,2,2,8,8,2]
plt.plot(x,y,color = "black")
plt.plot(c1,s1,color = "black")
plt.text(2,5,"front",color = "blue",fontsize=10)
plt.text(5,4,"front",color = "blue",fontsize=10)
control_points = [
    np.array([(4,1),(4.5,5),(6,8)]),
    np.array([(0.8,2),(3.5,0.5),(4,1)]),
    np.array([(5,12.5),(5.5,8),(6,8)]),
    np.array([(8,0.5),(9,2),(5,6),(10,8.2)]),
    np.array([(10,8.2),(10.3,7.8),(12,8)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("pattern-9")
plt.xlim(0,15)
plt.ylim(0,15)
plt.grid(True)
plt.show()