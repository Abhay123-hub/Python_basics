## let us study union and intersection of sets in python
## which we have studied in class 11 in mathematics subject
set1 = {1,2,3}
set2 = {2,3,4,5}
print(set1.union(set2)) ## it will return {1,2,3,4,5}
## there will be no effect or change in set1 ,set2
print(set1)
print(set2)
## taking intersection of both the sets
print(set1.intersection(set2))
print(set1)
print(set2)