import matplotlib.pyplot as plt
import numpy as np
half = np.linspace(np.pi/2, 3*np.pi/2, 100)
x = np.cos(half)
y = np.sin(half)
plt.plot([0,0],[-1,1],"b") 
plt.fill(x, y, alpha=0.2)
plt.plot(x,y)
plt.gca().set_aspect('equal')
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("Side circle")
plt.grid(True)
plt.show()
