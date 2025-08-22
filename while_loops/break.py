## in this section we will study break statement in while loop
## break is used to terminate the loop when encountered

count = 0
while (count<=5):
    if(count>3):
        break
    print(count)
    count+=1
print("loop has been ended")