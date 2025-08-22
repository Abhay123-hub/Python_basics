## using indexing along with continue in for loop
lst = [1,2,3,4,5]
idx = 0
for i in lst:
    if(i==4):
        idx+=1
        continue
    print(i)
    idx+=1
    