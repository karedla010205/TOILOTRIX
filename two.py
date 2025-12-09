import matplotlib.pyplot as plt
import numpy as np
half = np.linspace(0,np.pi,100)
x = np.cos(half)
y = -np.sin(half)   
plt.plot([-1,1],[0,0])
plt.plot(x,y)
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("half circle")
plt.grid(True)
plt.show()
