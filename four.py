import matplotlib.pyplot as plt
import numpy as np
x = [1,3,2,1]   
y = [1,1,2,1]
plt.figure()
plt.plot(x, y, linewidth=2,markersize=3,marker="o",markeredgecolor="red")
plt.fill(x, y, alpha=0.3)
plt.title("Triangle")
plt.grid(True)
plt.show()