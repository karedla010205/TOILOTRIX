num = input("enter a mobile number:")
print(len(num))
try:
   if num.isdigit() and len(num) == 10:
       print("sms will sent to this number:",num)
except:
       print("string not supported")



# number = input("Enter Number Only")
# print(len(number))

# if number.isdigit() and len(number) == 10:
#     print(f"Sending ---- {number}")
# else:
#     print("Please enter Valid Mobile Number")


# number = int(input("Enter"))
# print(number)

