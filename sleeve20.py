import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [2,1,2,8,9,8]
y = [4,4,2,2,4,4]
plt.plot(x,y,color="black")
plt.text(4,4,"sleeve",color = "red",fontsize=12)
control_points = [
     np.array([(2,4),(4,4),(3,6),(5,7),(6.5,6.5),(6,4),(8,4)])
    
]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    #ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("sleeve")
plt.xlim(0,10)
plt.ylim(0,12)
plt.grid(True)
plt.show()