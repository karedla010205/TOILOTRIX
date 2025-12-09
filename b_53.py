import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BPoly
fig, ax = plt.subplots()
x = [2,8]
y = [2,2]
plt.plot(x,y,color = 'black')
control_points = [
    np.array([(2.7,2),(2.5,4.2),(2.9,4.2)]),
    np.array([(3.2,4.2),(2.5,6.5),(5,5),(5,7)]),
    # np.array([(4,6),(5,6),(5,7)]),
    np.array([(7,2),(7.2,4.2),(7,4.3)]),
    np.array([(7,4.3),(7.5,6.5),(5,5),(5,7)]),
    # np.array([(5,7),(5,6),(6,6)]),
    # np.array([(7,4.3),(7.3,6),(6,6)]
    # ),

]
for cp in control_points:
    curve = BPoly(cp[:, None, :], [0, 1])
    x = np.linspace(0, 1, 100)
    p = curve(x)
    # ax.plot(*cp.T, '-o')
    ax.plot(*p.T, linewidth=1.5, color='black')
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("backdrop-53")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()