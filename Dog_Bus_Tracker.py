# 🐾 Dog Bus Tracker — Challenge Steps
#
# 1. Start with a bus dictionary holding current passengers.
#    - Each seat number (1, 2, 3, ...) is a key
#    - Each value is another dictionary with each pet's:
#        • name
#        • breed
#        • pickup time
#        • dropoff time
#
# 2. Print a starting roster showing each pet’s seat, name, and pickup time.
#
# 3. Add one new pet if there’s room on the bus.  
#    - Use MAX_SEATS to limit capacity.  
#    - Dynamically assign the next seat number.  
#    - Print the updated roster showing all pets after pickup.  
#
# 4. Ask which pet leaves early.  
#    - Remove that pet from the bus.  
#    - Print a message saying they’ve headed home.  
#
# 5. Print a final roster listing the remaining pets and their dropoff times.

Bus = {
    1 : {
        "name" : "Yolo",
        "breed" : "German-sheperd",
        "pickup_time" : 12,
        "dropoff_time": 3
    },
    2 : {
        "name" : "Pride",
        "breed" : "Kangal",
        "pickup_time" : 8,
        "dropoff_time": 12
    },
    3 : {
        "name" : "Luffy",
        "breed" : "Doberman",
        "pickup_time" : 11,
        "dropoff_time": 4
    }
}  

max_seats = 5


def get_shitty_dog_info():
    dog = {}
    dog.update({
        "name": input("What's the dog's name? "),
        "breed": input("What's the dog's breed? "),
        "pickup_time": int(input("What's the pickup time? ")),
        "dropoff_time": int(input("What's the drop-off time? "))
    })
    return dog
    
def update_dog_in_bus(dog):
    for i in range(1, max_seats + 1):
        if i not in Bus:  # Seat is empty
            Bus[i] = dog
            print(f"Dog added to seat {i}!")
            break
    else:
        print("Bus is full! No empty seats available.")
    
def drop_off_shitty_dog():
    dog_name = input("Who is dropping off? ")
    seat_to_remove = None
    
    # Loop through keys (seat) and values (dog_info) together
    for seat_number, dog_info in Bus.items():
        if dog_info["name"] == dog_name:
            seat_to_remove = seat_number
            break  # Found the dog, stop searching
            
    # If we found a matching seat, delete it
    if seat_to_remove is not None:
        del Bus[seat_to_remove]
        print(f"{dog_name} dropped off! Seat {seat_to_remove} is now empty.")
    else:
        print(f"No dog named '{dog_name}' is currently on the bus.")
       

#update_dog_in_bus(get_shitty_dog_info())       
#print(f"{Bus}")
drop_off_shitty_dog()