#  🍕 Pizza Builder — Challenge Steps
#
# 1. Define a Pizza class that stores:
#    - size, crust type, and a list of toppings
# 2. Add a method to add a new topping
# 3. Add a method to remove a topping if it exists
# 4. Add a method to print pizza details:
#    - size, crust, and all toppings (or “No toppings yet!”)
# 5. Create a pizza object, customize it, and print the summary


class Pizza:
    def __init__(self,size="meduim",crust_type="cool",toppings = None ):
        self.size = size
        self.crust_type = crust_type
        self.toppings = toppings
        
    def add_toppings(self,topping):
        self.toppings.append(topping)
        
    def remove_toppings(self,topping):
        if topping in self.toppings:
            try:
                self.toppings.remove(topping)
                print(f"Toppings Removed : {topping}")
            except:
                print("something went wrong with tupple removal")
            finally:
                pass

    def details(self):
        print("---Pizza Details----")
        print( f"Size = {self.size}\ncrust = {self.crust_type}\ntoppings = {" - ".join(self.toppings)}")

my_pizza = Pizza("large","hard",["pineapple","tomato"])
my_pizza.details()
my_pizza.remove_toppings("pineapple")
print(my_pizza.toppings)
