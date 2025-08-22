## nested dictioanries in python programming language
dict = {"name":"Abhay Thakur",
        "score":{"math":98,
                 "physics":97,
                 "chemistry":99}}
## doing some changes in this nested dictionary
dict["score"]["math"] = 80
dict["score"]["chemsitry"] = 87
## this is how we can access data in nested dictionaries
print(dict["name"]) 
print(dict["score"])
print(dict["score"]["math"])
print(dict["score"]["physics"])
print(dict["score"]["chemistry"])