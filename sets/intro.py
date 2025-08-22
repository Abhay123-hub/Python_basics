""" set is the collection of unordered items.
Each Element in the set must be unique and immutable.
nums = {1,2,3}  ## simple example of set
if we write our set as {1,2,2,3}
our system will typecast it to {1,2,3} and length of set will be three not four
Important Note:
values which can be stored in the set are boolean,float,integer,string,tuple

we cannot store the list and dictionary inside the set as both dictionary and list are muttable

duplicates values are not allowed in a set,this is the biigest application of the set
## code for creating the empty set
null_set = set()
## we cannot define it as null_set = {} , it will become a dictionary
"""
nums = {1,2,3}
print(nums)
print(type(nums))
nums2 = {1,2,2,2}
print(nums2)
print(type(nums2))
nul_set1 = {}
print(nul_set1)
print(type(nul_set1))
null_set2 = set()
print(null_set2)
print(type(null_set2))