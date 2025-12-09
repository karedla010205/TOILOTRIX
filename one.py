import matplotlib.pyplot as plt
import numpy as np
x = [2, 4,6,4,2]   
y = [2, 4,2,0,2]
plt.figure()
plt.plot(x, y, linewidth=5,markersize =4,marker="o",markeredgecolor="red")
plt.fill(x, y, alpha=0.3)
plt.gca().set_aspect('equal', adjustable='box')
plt.title("Rhombus")
plt.grid(True)
plt.show()