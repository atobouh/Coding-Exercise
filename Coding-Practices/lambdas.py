def price_calc(start,hourly_rate):
    return lambda hours: start + hourly_rate * hours
    
walkin_cost = price_calc(10,30)
print(walkin_cost(2))




def price_calc(hours,start,hourly_rate=30):
    cost =  start + (hourly_rate*hours)
    return cost

print(price_calc(2,10))

print('Lambdas Exercise')
 
def join_list_no_duplicates(list_a,list_b):
   return list(set(list_a + list_b))
list_a = [1,2,3,4]
list_b = [3,4,5,6,7]
joiners = lambda a,b: list(set(a+b))
#write lambda below 
#join_list_no_duplicates = ...
print(join_list_no_duplicates(list_a,list_b))
print(joiners(list_a,list_b))


print('Lambdas Exercise')

#Complete the function so it returns a function
def create_quad_func(a,b,c):
    '''return function f(x) = ax^2 + bx + c'''
    return lambda x: a*x^2 + b*x + c
f = create_quad_func(2,4,6)
g = create_quad_func(2,4,6) 
print(f(2))
print(g(2))


print('Lambdas Exercise')

"""
the lesson here is we can use lambda functions as other functions argument 
as used in the sorted() function as a key=argument
"""

signups = ['MPF104', 'MPF20', 'MPF2', 'MPF17', 'MPF3', 'MPF45']

print(sorted(signups))  # Lexicographic: ['MPF104', 'MPF17', 'MPF2', 'MPF20', 'MPF3', 'MPF45']

by_number = sorted(signups, key=lambda code: int(code.removeprefix("MPF")))
print(by_number)  # Numeric: ['MPF2', 'MPF3', 'MPF17', 'MPF20', 'MPF45', 'MPF104']


print('Lambdas Exercise')

class Player:
   def __init__(self, name, score):
       self.name = name
       self.score =  score

Eric = Player('Eric', 116700)
John = Player('John', 24327)
Terry = Player('Terry', 150000)
player_list = [Eric, John, Terry]



#Exercise: Sort this by score using lambda!
sorter = sorted(player_list, key=lambda player: player.score)

for p in sorter:
    print(p.name, p.score)
