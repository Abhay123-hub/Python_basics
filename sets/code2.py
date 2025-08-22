## since we know that we cannot add muttable data type in set
## let us see what will happen if we try to do this
num = {1,2,(3,4)} ## adding tuple in set it will not throw any error
print(num)

num2 = {1,2,[4,5]} ## adding list to set which will throw the error
print(num2)
## same thing will happen for the dictionary