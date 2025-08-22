## write a program to find the factorial of first n numbers(using for loop)

number = int(input("Enter the number:\n"))
result = 1
for i in range(1,number+1):
    result = result*i
print(result)
