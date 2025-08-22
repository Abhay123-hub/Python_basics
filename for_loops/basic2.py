## for loops are used for sequential traverse ,for traversing list,tuples,strings etc.
## when ever we deal with any datatype we will be using for loop
tup = (1,2,3,4,5,"machine learning","data science")
for el in tup:
    print(el)

string = "Data Science and Applied Mathematics"
for chr in string:
    print(chr)


lst = ["machine learning","data science","deep learning","applied mathematics"]

for el in lst:
   
    if(el=="deep learning"):
        print("found",el)
        break
    print(el)
else:
    print("loop ended")

## here in the above case else statement will bve executed 
## only if for loop is executed fully 
## if we remove else of for loop the "loop ended" will always be printed

for el in lst:
    if(el == "deep learning"):
        print("found",el)
        break
    print(el)
print("loop ended")