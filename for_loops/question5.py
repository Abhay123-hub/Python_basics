## finding factorial of a number using while loop

number = int(input("Enter the number whose factorial you want:\n"))

count = 1
result = 1
while count<=number:
    result = result*count
    count+=1
print(result)
