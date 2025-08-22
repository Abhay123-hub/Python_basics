## write a program to count the numbers opf students with the 'A' grade in the 
## following tuple
tup = ("C","D","A","A","B","B","A")
print(tup.count("A")) ## to count the number of A in the tuple
## store these above values in a list
## and sort them from "A" to "D"
lst = []
lst.append(tup[0])
lst.append(tup[1])
lst.append(tup[2])
lst.append(tup[3])
lst.append(tup[4])
lst.append(tup[5])
lst.append(tup[6])

print("the new list formed is:\n",lst)
## now sorting the list in ascending order
lst.sort()
print(lst)