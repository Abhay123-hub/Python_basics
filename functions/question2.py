## write a function to print the elements of list in a single line(list is the parameter)

def lst_elements(lst):
    for element in lst:
        print(element,end = " ") ## end = "\n" by default 

lst = [1,2,3,4]
lst_elements(lst)