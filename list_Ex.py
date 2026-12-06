sales_w1 = [7,3,42,19,15,35,9]
sales_w2 = [12,4,26,10,7,28]
sales = []
another_day = input("How much sold this day?")
sales_w2.append(int(another_day))
sales = sales_w1 + sales_w2
print(f"Best Day = {max(sales)*1.5}$")
print(f"Worst day = {min(sales)*1.5}$")
print(f"sales week1 = {sum(sales_w1)*1.5}$,\nsales week2 = {sum(sales_w1)*1.5}$, \ntotal_Sales = {sum(sales)*1.5}$")