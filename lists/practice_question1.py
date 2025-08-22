## write a program to ask the user to enter names of their three favourite movies and
## store them in a list
first_movie = input("Enter your first favourite movie name:\n")
second_movie = input("Enter your second favourite movie name:\n")
third_movie = input("Enter your third favourite movie name:\n")

lst = []
lst.append(first_movie)
lst.append(second_movie)
lst.append(third_movie)
print(lst)