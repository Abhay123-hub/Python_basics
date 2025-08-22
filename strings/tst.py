text = "my name is joj , i eat kok"
print(text.split( ))
print(type(text.split( )))
lst = text.split( )
palindrome_lst = [] 
for word in lst:
    if word == word[::-1] and len(word)>1:
        palindrome_lst.append(word)
print(palindrome_lst)