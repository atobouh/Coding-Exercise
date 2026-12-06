names = ["bill"]
names1 = ["John"]

friends_list = names + names1

def Friend_Invite(friend):
    for names in friend:
        capitalized_name = names.title()
        print(f"Yo {capitalized_name}, you invited to my party on saturday")
    
    
def add_friend() :
    new_friend = []
    new_friend.append(input("Whats your Name ?"))
    return new_friend

Friend_Invite(friends_list)
Friend_Invite(add_friend())



