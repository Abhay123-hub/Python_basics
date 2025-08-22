f = open("demo.txt","a+")
data = f.read()
print(data)
f.write("\nhello")