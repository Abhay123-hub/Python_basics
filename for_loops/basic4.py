## can we also follow index of the list
## in for loop

lst = [1,2,3,4,5]

idx = 0
for i in lst:
    if(i==4):
        print("found",idx)
        break
    idx+=1
    