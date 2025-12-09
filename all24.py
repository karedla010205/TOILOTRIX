import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots(figsize=(10,7))  
x = [5,3,5,15,17,15]
y = [105,105,95,95,105,105]
c = [3,3,13,12.5,3]
s = [20,5,5,6.5,6.5]
c1 = [12.5,13,11,10.5]
s1 = [6.5,32,32,6.5]
c2 = [6,9,9,6,6]
s2 = [50,50,48.5,48.5,50]
c3 = [15,18,18,15.5]
s3 = [45,45,20,20]
c4 = [2,3]
s4 = [60,75]
c5 = [15,15,13,13,15]
s5 = [60,76,76.5,59,60]
c6 = [7,10,10,7,7]
s6 = [93,93,91.5,91.5,93]
plt.plot(x, y, color="black")
plt.plot(c,s, color="black")
plt.plot(c1,s1, color="black")
plt.plot(c2,s2,color="black")
plt.plot(c3,s3,color="black")
plt.plot(c4,s4, color="black")
plt.plot(c5,s5,color="black")
plt.plot(c6,s6,color="black")
plt.text(5,70,"frontcut",color = "red",fontsize=10)
plt.text(8,102,"sleeve",color = "red",fontsize=10)
plt.text(5,15,"backcut",color = "red",fontsize=10)
plt.text(16,40,"patti",color = "red",fontsize=10)
control_points = [
     np.array([(5,105),(8,105),(10,120),(13,105),(15,105)]),
     np.array([(9,48.5),(8,30),(11,32)]),
     np.array([(6,48.5),(6.5,17),(3,20)]),
     np.array([(15,45),(16,32),(15.5,20)]),
     np.array([(10,91.5),(10,75),(13,76.5)]),
     np.array([(7,91.5),(7.5,73),(3,75)]),
     np.array([(2,60),(5,47),(10,57),(13,59)])
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.title("sahithi")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.xlim(0, 40)
plt.ylim(0, 100)
ax.set_yticks(np.arange(0, 121, 5))
ax.set_xticks(np.arange(0, 41, 5))
plt.grid()
plt.show()