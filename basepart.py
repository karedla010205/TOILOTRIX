import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
# plt.figure(figsize=(15,10))
control_points = [
     np.array([(1,1),(10,1)]),
     np.array([(8,1),(8,9)]),
     np.array([(10,1),(10,9)]),
     np.array([(10,9),(8,9)]),
     np.array([(1,1),(1,6)]),
     np.array([(1,6),(4,6),(3,6),(2.5,15)]),
     np.array([(2.5,15),(5,15)]),
     np.array([(5,15),(5,10),(5.8,9),(8,9)])
]

for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    # ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
ax.set_xlim(0, 20)
ax.set_ylim(0, 20)
ax.set_xticks(np.arange(0, 21, 1))  
ax.set_yticks(np.arange(0, 21, 1))
ax.grid(True)
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("base")
plt.xlim(0,20)
plt.ylim(0,20)
plt.show()