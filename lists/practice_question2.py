## question:write a program if a list contains a plaindrome of elements
## so what actually is plaindrome ,palindrome is that word 
## which looks exactly same if we look it from front side or from
## back side like mam,racecar,nun etc.
## palindrome list is that list which looks exactly same
## if we see it from start or from end 
## like [1,2,1] is a plaindrome list

## given the list find these are palindrome or not
lst1 = [1,2,3,2,1]
lst2 = [1,"abc","abc",1]

lst3 = lst1.copy() ## same list as of lst1
lst4 = lst2.copy() ## same list as of lst2

lst3.reverse() ## reverses the list
lst4.reverse()
if(lst1 == lst3):
    print("lst1 is a palindrome list")
else:
    print("lst1 is not a palindrome list")

if(lst2==lst4):
    print("lst2 is a palindrome list")
else:
    print("lst2 is not a palindrome list")