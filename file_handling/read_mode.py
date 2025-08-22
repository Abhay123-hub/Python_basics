"""Python as a language can be used to perform opeartions on files(read and write mode) 
types of files:
text files(.txt,.docx)
binary files(.mp4.mov.jpeg)  

we have to open a file before reading or writting

          """

## let us do read operations on a file

f = open("demo.txt",'r')
data = f.read()
print(data)
f.close() ## of you open the file you must close the file after doing the operations

## now i can also print based on characters
f = open("demo.txt",'r')
data = f.read(40) ## i want only first five characters of teh demo.txt file
print(data)
f.close()


## with f.read() i am able to get entire text of file
## but what if i want only line by line code 
## then i can use f.readline()
f = open("demo.txt") ## by default there is reading mode that is 'r'
data = f.read()
line1= f.readline()
print(line1)

""" There is a concept of cursors 
when we execute f.read() whole file gets printed and cursor is at end of text file
so if we perform f.readline() after this nothing will get printed because cursor is at last of the file
            """







