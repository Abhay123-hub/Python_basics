""""  You are given a list of subjects for students.Assume one classroom is required for one subject
.How many class rooms are needed by all students
subjects are 
'python','java','C++','python','javascript','java','python','Java','C++','C'

            """

num = set()
num.add('python')
num.add('java')
num.add('C++')
num.add('python')
num.add('javascript')
num.add('java')
num.add('python')
num.add('java')
num.add('C++')
num.add('C')
print(num)
print("The class rooms needed by all students are:\n",len(num))

