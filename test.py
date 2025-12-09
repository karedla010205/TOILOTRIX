import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x3 = 16
y3 = 19
length = int(input("Enter Blouse Length: "))
width = int(input("Enter Blouse Width: "))
x1 = [3, width+3]     
y1 = [length,length] 
ax.plot(x1,y1, color='r')
x2 = [1, 1,10,10,8,8]     
y2 = [length-9,1,1,length-6,length-6,1] 
ax.plot(x1,y1,x2,y2, color='black')
cp = np.array([
    (3,length),
    (3.5,length-9),
    (1,length-9)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
# ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (6,length),
    (5,length-6),
    (8,length-6)
])

curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
# ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
plt.xticks(range(0, 16, 1))
plt.yticks(range(0, length+10, 1))
plt.xlabel("x")
plt.ylabel("y")
plt.xlim(0, x3)
plt.ylim(0, length+10)
plt.grid()
plt.show()
