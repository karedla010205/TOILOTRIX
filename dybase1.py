import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = int(input("enter x:"))
y = int(input("enter y:"))
x1 = input("enter x values:")
x1 = [float(i) for i in x1.split(",")]
y1 = input("enter y values:")
y1 = [float(i) for i in y1.split(",")]
x2 = input("enter x2 values:")
x2 = [float(i) for i in x2.split(",")]
y2 = input("enter y2 values:")
y2 = [float(i) for i in y2.split(",")]
# x3 = input("enter x3 values:")
# x3 = [float(i) for i in x3.split(",")]
# y3 = input("enter y3 values:")
# y3 = [float(i) for i in y3.split(",")]
plt.plot(x1,y1,color = "black")
plt.plot(x2,y2,color = "black")
# plt.plot(x3,y3,color = "black")
# control_points = []
# curves = int(input("Enter number of curves: "))
# for i in range(curves):
#     print(f"\n--- Curve {i+1} ---")
#     n = int(input("How many points in this curve? "))
    
#     pts = []
#     for j in range(n):
#         x = int(input(f"  Enter x{j+1}: "))
#         y = int(input(f"  Enter y{j+1}: "))
#         pts.append((x, y))
#     control_points.append(np.array(pts))
# for cp in control_points:
#     curve = BPoly(cp[:, None, :], [0, 1])
#     x = np.linspace(0, 1, 100)
#     p = curve(x)
#     #ax.plot(*cp.T, '-o')
#     ax.plot(*p.T, linewidth=1.5, color='black')
ax.set_xlim(0, x)
ax.set_ylim(0, y)
ax.set_xticks(np.arange(0, x, 1))  
ax.set_yticks(np.arange(0, y, 1))
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("dynamic basepart")
plt.xlim(0,x)
plt.ylim(0,y)
plt.grid(True)
plt.show()