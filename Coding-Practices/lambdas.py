def price_calc(start,hourly_rate):
    return lambda hours: start + hourly_rate * hours
    
walkin_cost = price_calc(10,30)
print(walkin_cost(2))




def price_calc(hours,start,hourly_rate=30):
    cost =  start + (hourly_rate*hours)
    return cost

print(price_calc(2,10))
