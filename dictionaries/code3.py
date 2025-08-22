## in this section we will be syudying about diffrent 
## methods in dictionary

dict = {"name":"Abhay",
        "field":"Artificial Intelligence Engineering",
        "subjects":["python","machine learning","deep learning","matheatics","data science"],
        "jobs":("AI Engineer","ML Engineer","Data Scientist","Data Engineer","MLops Engineer")}

## method for accessing keys in the dictionary
print(dict.keys())
## this comes under dict_keys so we can typecast it into list datatype
print(list(dict.keys()))
## method for returning all values of dictionary
print(list(dict.values()))
## method for returning all key:value pairs in dictionary
print(list(dict.items()))
## if i want to add another dictionary elements in the above dictionary
## we can simply do this task by perfroming this line of code
new_dict = {"core_basics":"Mathematics","logic":"data structures and algorithms","name":"Nitsih Singh"}
print(dict.update(new_dict))
print(dict)
