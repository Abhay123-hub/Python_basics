## when a function calls itself repeatedly then we get recursion
## suppose we get a task
## we get a number as input we print from that number to one
## we will do this same task by using both loop and recursion
def show(n):
    for i in range(n,0,-1):
        print(i)
show(5)
print("\n\n")
## can we do the same task by using the concept of recursion

def show(n):
    if(n==0):
        return 
    print(n)
    show(n-1) ## this is a recursive function
    print("hello world")
show(5)
