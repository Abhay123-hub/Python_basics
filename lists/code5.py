## just like we do sorting on numbers in list
## similarly we can do the sorting on strings in list
lst = ["abhi","abhay","bhanu","dogesh"]
lst.sort(reverse = True) 
## sorting in list is done based on first letter of each word
## but if i try to do sort a list containing elements of different data types
## it will throw an error
## because sorting is only applicable to list containing elements of single datatype only
print(lst)