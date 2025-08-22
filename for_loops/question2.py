## search for number x in the tuple using for loop

tup = (1,4,9,16,25,36,49,64,81,100)
for i in tup:
    if(i==25):
        print("found",i)
        break
    print(i)
else:
    print("could not find the number")