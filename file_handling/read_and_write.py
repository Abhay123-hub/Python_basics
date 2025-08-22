f = open("demo.txt","r+")
## this is read and write mode using this mode i can do both read and write operations on my file
# data = f.read()
# print(data)
## now done with read opeartion
## now we will do write operation
f.write("machine learning")
f.close() ## after read operation cursor inside the file is at end if i skip the read opeartion
## the cursor inside the file will be at the top
## it will not overwrite the all file but form start 