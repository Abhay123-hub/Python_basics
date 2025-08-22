## here we are going to explore tuples in python programming language
## A tuple is a built in data type that lets us create immutable sequence of values

tup = (1,2,3,"a")
print(tup)
print(type(tup))

## if we need to define a tuple of single element only then we need to take care
tup1 = ("a") ## this will not be taken as tuple 
## but it will be taken as int value only
## if we need to define it as a tuple then apply comma aftre this
print(type(tup1))
tup2 = ("a",)
print(type(tup2))