import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [1,1.5]
y = [2,6]
c = [8.2,8,9.5,9.8]
s = [1.7,7,7,2]
c1 = [6,4,4,6]
s1 = [12,12,12.3,12.3]
plt.text(6, 6,"frontcut",color = "red",fontsize=12)
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
plt.plot(c1,s1,color = "black")
#plt.plot(c2,s2,color = "black")
control_points = [
     np.array([(1,2),(4,0),(6,0),(5,1),(9.8,2)]),
     np.array([(6,12.3),(6,7.2),(5.7,6.2),(7,7),(8,7)]),
     np.array([(4,12.3),(4,7),(4.7,6),(1.5,6)])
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