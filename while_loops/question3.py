## question:print the multiplication table of number n
## i will take number n as input from the user

number = int(input("enter the number whose multiplication you want:\n"))

count = 1
while count<=10:
    print(f"{number}*{count} = {number*count}")
    count+=1

