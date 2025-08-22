## grading the students based on their marks

marks = int(input("Enter the student marks:\n"))

if(marks>=90):
    print("Grade A")
elif(marks<90 and marks>=80): ## the both condition must be satisfied  
    print("Grade B")
elif(marks<80 and marks>=70):
    print("Grade C")
elif(marks<70):
    print("Grade D")
else:
    print("not valid marks")

print("the code has been ended!")
