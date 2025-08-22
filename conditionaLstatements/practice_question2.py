## write a program to find the greates of three numbers provided by th user

num1 = int(input("Enter the first number:\n"))
num2 = int(input("Enter the second number:\n"))
num3 = int(input("Enter the third number:\n"))

# if(num1>num2):
#     if(num1>num3):
#         print(f"{num1} is greatest")
#     else:
#         print(f"{num3} is greatest")
# elif(num2>num1):
#     if(num2>num3):
#         print(f"{num2} is greatest")
#     else:
#         print(f"{num3} is greatest")

## this above program will not handle the condition of quality
if(num1>=num2 and num1>=num3):
    print(f"{num1} is greatest")
elif(num2>=num1 and num2>=num3):
    print(f"{num2} is greatest")
else:
    print(f"{num3} is greatest")
