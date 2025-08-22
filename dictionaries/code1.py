## Dictionaries are used to store data values in key:value pairs.
## They are undordred,mutable(changable) and do not allow duplicate keys
## "key":value

dict = {
    "name":"Abhay Thakur",
    "field":"Artificial Intelligence Engineering",
    "core_subjects":["Python","Mathematics","Machine Learning","Deep Learning"],
    "positions":("AI Enginner","AI Devolper","AI Research Engineer")
}
## as dictionary is muttable
## so we can do changes in the dictionary
dict["name"] = "Harry" ## it will overlap the previous key
## cretaing a new key in the dictionary
dict["cloud"] = ["fastapi","render","docker","azure","aws"]

print(dict)
print(dict["name"])
print(dict["field"])
print(dict["core_subjects"])
print(dict["positions"])
print(dict["cloud"])
