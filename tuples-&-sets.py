car_wash = ("soap","brush","freshner") #A tuple 
bike_wash = {"hello","goodbye","tomorrow","hello","midday"} # a set
print(bike_wash)
print(car_wash)
print(car_wash[2])


#empty_set = {} # this is wrong, this is a dictionary
#sets are unordered and faster

#1. Check if ‘Eric’ and ‘John’ exist in friends
#2. combine or add the two sets 
#3. Find names that are in both sets
#4. find names that are only in friends
#5. Show only the names who only appear in one of the lists
#6. Create a new cars-list without duplicates

friends = {'John','Michael','Terry','Eric','Graham'}
my_friends = {'Reg','Loretta','Colin','John','Graham'}
cars =['900','420','V70','911','996','V90','911','911','S','328','900']


exist = {'John','Eric'}
print(friends.issuperset(exist)) # print('Eric' in friends and 'John' in friends)
print(friends.union(my_friends))
print(friends.intersection(my_friends))
print(friends.difference(my_friends))
print(my_friends.difference(friends))
new_cars = set()
new_cars.update(cars)
print(new_cars)