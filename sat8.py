import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [1,1,8.5,8,1]
y = [14,1.5,1.5,2,2]
c = [8,8.3,7,6.5]
s = [2,10,10,2]
c1 = [1,4,4,2.5]
s1 = [14,14,13.6,13.6]
c2 = [11,13,13,10.5]
s2 = [4,4,12,12]
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
plt.plot(c1,s1,color = "black")
plt.plot(c2,s2,color = "black")
plt.text(2, 5,"back",color = "red",fontsize=10)
plt.text(11.5,10,"patti",color = "red",fontsize=10)
control_points = [
    np.array([(7,10),(3.8,9),(4,13.6)]),
    np.array([(10.5,12),(11.5,8),(11,4)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("pattern-8")
plt.xlim(0,15)
plt.ylim(0,15)
plt.grid(True)
plt.show()