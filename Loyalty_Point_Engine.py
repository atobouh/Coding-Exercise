purchases = [100, 100, 100]

def earn_points(price):
    return price * 3

def tier_label(points):
    if points < 100:
        return "Bronze"
    elif 100 <= points <= 499:
        return "Silver"
    else:
        return "Gold"

def get_summary():
    total_points = 0
    total_spent = 0
    
    for price in purchases:
        total_spent += price
        total_points += earn_points(price)
        
    final_tier = tier_label(total_points)
    print(f"Total dollar spent = {total_spent}\nTotal points earned = {total_points}\nFinal tier = {final_tier}")

get_summary()