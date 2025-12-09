import matplotlib.pyplot as plt
x = [2,4,6,8,10,6,4]
y = [6,4,6,4,6,2,4]
plt.plot(x,y)
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-2")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()