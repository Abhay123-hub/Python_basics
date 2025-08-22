## write a program to find sum of first n numbers (using while)
n = int(input("Enter the number:\n"))
count = 0
sum = 0
while count<=n:
    sum = sum + count
    count+=1
   
print(sum)
