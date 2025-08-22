## understanding default parameters in functions
## assigning a default value to parameter which is used when no argument is passed

def get_sum(a=1,b):
    return a+b
ans = get_sum(4)
print(ans)
