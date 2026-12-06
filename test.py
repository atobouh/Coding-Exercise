

friends = ["hello", "Big", "Claude"]
print(len(friends))
print(friends[:2])
print(friends.count("Big"))
print(friends.sort())
if (len(friends) < 6):
   print(f"is this for real? {len(friends)} friends only ? hahaha")
else:
    print("Wow you a star")
friends.sort(reverse=True)
print(friends)
friends.reverse()
print(friends)
print(max(friends)) #[max:min] compares elements unicode/ascii values character by character 
test = ["ccc","ccc","cca"]
print(min(test))
friends.append("Nigga")#add an elements to the List 
print(friends)
friends.insert(1,"you are")
print(friends)
friends[2]="Small"
print(friends)
#friends.extend("Another list")
friends.remove("you are")
print(friends)
model = friends.pop(3) #Pop() serves as removal by retreival remove from the list, and store it in a value
print(model)

friends.extend(test) # merges two lists
new_Friends = friends.copy()
print(new_Friends)
friends.clear()
print(friends)
del friends
print(friends)




