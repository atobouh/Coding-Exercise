#set-up three stores with contents in dictionaries
#items:prices
#bought by typing the items name(input necessary)
#bought items are removed from respective store
#Print collected Item


from rich import print as rprint
from rich.panel import Panel
from rich.prompt import Prompt




sword_shop = {
    "dagger":23.5,
    "excalibur":54,
    "longsword":20,  
}
book_shop = {
    "key of solomon":235,
    "manual of insects":594,
    "exvatitus":200,  
}
buff_shop = {
    "speedup":45,
    "revive":2000,
    "fireball":500,
}


store = {}#big manager
client_bag = []
def remove_from_stock(item,*shops):
    for i in shops:    
        if i.get(item) != None:   
            i.pop(item)
    
def store_manager(*shops):
    #here im listing data to know how to process it 
    counter = 1
    for i in shops:
       # print(f"Shop {counter} has items : {i.items()}\n")
        counter += 1
        store.update(i.items()) # im unifying all shops under one store
   #print(store)       
    
    
store_manager(book_shop,buff_shop,sword_shop) # this was for visual follow



def store_clerk():
    rprint(Panel.fit("[italic red]Welcome to Algorna[/italic red]\nPS: type your item name or type Exit to leave", border_style="red"))
    rprint(Panel.fit("What do you Wish to purchase ?"))
    req_item = Prompt.ask("> ",default="Exit")
    while  req_item.capitalize() != "Exit": 
        print(f"{req_item} -- {store.get(req_item,"Item Not in Store, Select something else")}")#just check through the store 
        if store.get(req_item) != None:
            client_bag.append(req_item)
            store.pop(req_item)
            remove_from_stock(req_item,book_shop,buff_shop,sword_shop)
        rprint(Panel.fit("What do you Wish to purchase ?"))
        req_item = Prompt.ask("> ",default="Exit")
    else:  
        rprint(Panel.fit("Thank You for visiting Algorna"))


store_clerk()
if client_bag != []:
    print(f" Final Purchase =  {",".join(client_bag)}")
