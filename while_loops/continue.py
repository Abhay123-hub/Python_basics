## using continue statement inside while loop

## continue statement: terminates execution in the current iteration and continues execution of the loop
## with the next iteration

## i need to see where actually i can use continue statement in loops
## i want to count number for 1 to 10
## but i do not want 6 in my counting

count =1
while (count<=10):
    if(count==6):
        count+=1
        continue
    print(count)
    count+=1
print("loop ended")
