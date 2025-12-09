import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [1,1,8.5,8,1]
y = [15,1.5,1.5,2,2]
c = [4,6,6,4.3]
s = [17.5,17.2,16.7,17]
c1 = [8,8.5,7,6.5]
s1 = [2,10,10,2]
c2 = [10,12.2,12.2,9.8]
s2 = [4,4,13,13]
plt.plot(x,y,color="black")
plt.plot(c,s,color="black")
plt.plot(c1,s1,color="black")
plt.plot(c2,s2,color="black")
plt.text(2,7.5,"backcut",color = "red",fontsize=12)
plt.text(11,11,"patti",color = "red",fontsize=12)
control_points = [
     np.array([(1,15),(3,15),(4,17.5)]),
     np.array([(6,16.7),(5,10),(7,10)]),
     np.array([(9.8,13),(11,10.5),(10,4)])
    
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backcut")
plt.xlim(0,15)
plt.ylim(0,20)
plt.grid(True)
plt.show()