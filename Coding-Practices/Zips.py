nums = '123465' 
letters = ['a','b','c','d']
names =['John','Eric','Michael','Graham','Joe']
combo = list(zip(nums,letters,names))
#print(combo)
combo = zip(nums, letters)
other = combo

print(combo)
print(next(other))





"""
Zip command is a merger and iterator it tuples up elements of matching list
(match by same lenght) the rest is discarded or assigned to None(in mode strict =true)

its in two steps merger  then iterator
thats why 
print(combo) retrns an object and not a variable's value 
 and list(combo) helps append steps within the list 
"""
