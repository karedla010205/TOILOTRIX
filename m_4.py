import matplotlib.pyplot as plt
x = [2,5,8,6.5,3.5]
y = [4,8,4,6,6]
plt.plot(x,y)
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("model-4")
plt.xlim(0,10)
plt.ylim(0,10)
plt.grid(True)
plt.show()