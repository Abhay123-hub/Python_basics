## write and read operation
## this operation is different from read and write operation
f = open("demo.txt","w+")
## let us read from this
data = f.read()
print(data)
f.write("ML is the future")
data = f.read()
print(data)