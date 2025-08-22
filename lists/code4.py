## now i will be exploring list methods in python
lst = [2,1,3]
lst.append(4) ## this will add particular element in the last of the list
## but if we print it we will get nothing
## it does not return anything but just applies the operation on the list
print(lst.append(4))
lst.sort() ## will sort the list in ascending order
## like [1,2,3]
lst.sort(reverse=True) ## sorts the list in descending order

lst.reverse() ## reverses the list
## i can add any element inside the list at end using lst.append()
## what if i want to add any element at any particular position
lst.insert(0,5) ## adding 5 at 0 index
## here the thing is after doing this operation the element which was in zero index
## will go to next index that is 1 and next each element will shift by one index
lst.remove(4) ## will remove the first occurence of the list in list
## removing any element at any particular index
lst.pop(4) ## will remove the element from the list at zeroth index
print(lst)


