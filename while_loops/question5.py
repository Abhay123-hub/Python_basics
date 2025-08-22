## search for a number x in the tuple using loop

tup = (1,4,9,16,25,36,49,64,81,100)

## lets take that number from the user as input
number  = int(input("enter the number:\n"))

count=0
while count<len(tup):
    if tup[count] == number:
        print("The number lies at this index inside the given tuple: ",count)
        break
    
    count+=1
print(count)
    
