import matplotlib.pyplot as plt
num = int(input("enter num:"))
num1 = int(input("enter num1:"))
x1 = input("enter x values:")
x1 = [float(i) for i in x1.split(",")]
y1 = input("enter y values:")
y1 = [float(i) for i in y1.split(",")]
plt.plot(x1,y1)
plt.xlabel("x--axis")
plt.ylabel("y--axis")
plt.title("eleven")
plt.xlim(0,num+5)
plt.ylim(0,num1+5)
plt.grid(True)
plt.show()