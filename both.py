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
c2 = [2.5,0,2.5,12.5,15,12.5]
s2 = [20,20,15,15,20,20]
c3 = [15,29,30,15,15]
s3 = [2.5,2.5,2,2,10]
c4 = [29,30,27,26 ]
s4 = [2.5,15,15,2.5]
c5 = [17.5,22,22,17.5,17.5]
s5 = [25,25,24.5,24.5,25]
c6 = [33,38,38,34]
s6 = [19,19,7,7]
plt.text(2.5,5,"frontcut",color = "red",fontsize=10)
plt.text(5,20,"sleeve",color = "red",fontsize=10)
plt.text(20,10,"backcut",color = "red",fontsize=10)
plt.text(35,15,"patti",color = "red",fontsize=10)
plt.plot(x,y,color = "black")
plt.plot(c,s,color = "black")
plt.plot(c1,s1,color = "black")
plt.plot(c2,s2,color = "black")
plt.plot(c3,s3,color = "black")
plt.plot(c4,s4,color = "black")
plt.plot(c5,s5,color = "black")
plt.plot(c6,s6,color = "black")
control_points = [
     np.array([(1,2),(4,0),(6,0),(5,1),(9.8,2)]),
     np.array([(6,12.3),(6,7.2),(5.7,6.2),(7,7),(8,7)]),
     np.array([(4,12.3),(4,7),(4.7,6),(1.5,6)]),
     np.array([(2.5,20),(5,20),(7.5,30),(10,20),(12.5,20)]),
     np.array([(22,24.5),(21,15),(27,15)]),
     np.array([(15,10),(20,10),(17.5,24.5)]),
     np.array([(33,19),(35,17.5),(34,7)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("both")
plt.xlim(0,40)
plt.ylim(0,30)
plt.grid(True)
plt.show()