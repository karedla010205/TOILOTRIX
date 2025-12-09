import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x3 = 20
y3 = 20
length = int(input("Enter Blouse Length: "))
width = int(input("Enter Blouse Width: "))
x1 = [10.5, width+2]     
y1 = [length,length] 
ax.plot(x1,y1, color='r')
x2 = [8,18,18,16,16]     
y2 = [1,1,length-6,length-6,1] 
ax.plot(x1,y1,x2,y2, color='black')
cp = np.array([
    (5.25,length-6),
    (5,length-12),
    (8,1)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
# ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (14,length),
    (13.5,length-6),
    (16,length-6)
])

curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
# ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (10.5,length),
    (10.5,length-3),
    (4.5,length-3)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
# ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
cp = np.array([
    (4.5,length-3),
    (4,length-5),
    (5.25,length-6)
])
curve = BPoly(cp[:, None, :], [0, 1])
x = np.linspace(0, 1, 100)
p = curve(x)
# ax.plot(*cp.T, '-o')
ax.plot(*p.T, linewidth=1.5, color='black')
plt.xticks(range(0, length+10, 1))
plt.yticks(range(0, length+10, 1))
plt.xlabel("x")
plt.ylabel("y")
plt.xlim(0, length+10)
plt.ylim(0, length+10)
plt.grid()
plt.show()
