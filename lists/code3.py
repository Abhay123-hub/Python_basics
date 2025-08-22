## now we will be doing the slicing of the lists
## slicing of lists is totally same as slicing of strings

marks = [83,72,90,65,76] ## defined a list
## let us do slicing operations on this
print(marks[1:4]) ## [72,90,65]
print(marks[:4]) ## similar to [0:4] which is [83,72,90,65]
print(marks[1:]) ## similar as [1:len(marks)] which is [72,90,65,76]
print(marks[-3:-1]) ## [90,65]
