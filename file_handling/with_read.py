with open("demo.txt","r") as f:
    data = f.read()
    print(data)
## here we do not need to use f.close() with function automatically do this thing for us