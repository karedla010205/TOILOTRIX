import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
fig, ax = plt.subplots()
ellipse = Ellipse((0, 0), width=3, height=3,fill=False, edgecolor='black')
ax.add_patch(ellipse)
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.xlim(-5,5)
plt.ylim(-5,5)
plt.title("ellipse")
plt.grid(True)
plt.show()
