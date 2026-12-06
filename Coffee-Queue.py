menu = ["latte",3.50,"americano",3.00,"espresso",2.50]
total_price = 0
drink_count = 0
order_list = []
order = "nothing"
name = input("Welcome to the Queens Cafe, whats your name:")
print(f"Please {name} take your orders , when done, type done")
while order != "done":
    order = input("whats your order:")
     
    if order in menu and order != "done":
        order_list.append(order)
        drink_count += 1
        print(f"+1 {order} it is ")
        total_price += menu[menu.index(order)+1]
    else:
        print("Drink Not in Menu ")
else:
    unique_order_lists = list(dict.fromkeys(order_list))
    
    # Create a formatted list showing quantities, e.g., ["3x latte", "1x espresso"]
    item_summary = [f"{order_list.count(drink)}x {drink}" for drink in unique_order_lists]
    
    print(f"You ordered {drink_count} drinks\n{', '.join(item_summary)}\nthis all costs {total_price}")

# ☕ Coffee Order Queue Challenge
# 1. Set up two variables: one for total price, one for drink count
# 2. Start a while True loop
# 3. Ask for the customer's name
# 4. If the name is "done", break the loop
# 5. Ask for their drink order
# 6. If it's "latte", add 3.50 to total and +1 to drink count
#    If it's "americano", add 3.00 to total and +1 to drink count
#    If it's "espresso", add 2.50 to total and +1 to drink count
# 7. If it's not one of those drinks, print a warning and continue
# 8. After the loop, print total number of drinks and total price