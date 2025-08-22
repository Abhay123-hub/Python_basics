## write a function to find the factorail of n(n is the parameter)



def factorial(number):
    ans = 1
    for i in range(1,number+1):
        ans*=i
    print(ans)

factorial(7)

def calc_factorial(number):
    count = 1
    ans = 1
    while count<=number:
        ans*=count
        count+=1
    print(ans)
calc_factorial(7)