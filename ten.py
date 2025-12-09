import matplotlib.pyplot as plt
import numpy as np
x = [6,4,2]
y = [6,0,6]
plt.plot(x,y)
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("ten")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()