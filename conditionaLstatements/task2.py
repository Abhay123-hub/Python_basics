## this is the second task of the conditional statements 

light = "pink"

if(light == "green"): ## this condition will always be checked
    print("Go")
elif(light=="yellow"): ## this condition will be checked if first one is not satisfied
    print("wait")
elif(light=="red"): ## this will be checked if both two not satisfied
    print("stop")
else: ## it will print if no condition is satisfied
    print("The traffic light is broken")

print("This is the end of the code") ## it will always be printed
## because it is outside the if-else block