csv = 'Eric,John,Michael,Terry,Graham:TerryG;Brian'
friends_list = ['Exercise: fill me with names']
friends_list.clear()
first_part = csv.split(",")[:4]
third_part = csv.split(";")[1]
second_part = csv.split(":")[1].split(";")[0]
friends_list.extend(first_part)
friends_list.append(second_part)
friends_list.append(third_part)
print(friends_list)
# From the list above fill a list(friends_list) properly
# with the names of all the friends. One per "slot"
# you may need to run same command several times
# use print() statements to work your way through the exercise

first_part = csv.split(",")[:4]
third_part = csv.split(";")[1]
second_part = csv.split(":")[1].split(";")[0]
friends_list.extend(first_part)
friends_list.append(second_part)
friends_list.append(third_part)

