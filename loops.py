print('Guessing game') 
# Guess the correct number in 3 guesses. If you don’t get it right after 3 guesses you lose the game. 
# Give user input box: 1. To capture guesses, 
# print(and input boxes) 1. If user wins 2. If user loses
# Tip:( remember you won’t see  print statements durng execution, so If you want to see prints during whle loop, then print to the input box
num = 12
limit = 0
ini = 0

def guess(): 
    value = int(input("Guess The number: "))
    return value 
 
ini = guess()
while limit < 6:
    if ini != num:
        # FIX 1: Assign the returned value to 'ini' so it updates 
        print("Wrong Guess Try again")
        if ini < num:
            print("Guess Higher")
        else:
            print("Guess Lower")
        ini = guess()
        limit += 1
        
    # FIX 2: Check 'ini' instead of calling guess() a second time
    elif ini == num:
        print(f"You Guessed the Right Number it was {num}")
        break
else:
    print("Game over")



#Modification 1: number 1-100, tell user if guess is too high/low ,and let them have 5-10 guesses.
# Tip:( remember you won’t see  print statements during execution, so If you want to see prints during whle loop, print to the input box (This is specific to this platform)