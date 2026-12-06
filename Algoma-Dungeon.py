from rich import print as rprint
from rich.panel import Panel 
from art import *

rprint(Panel.fit("Welcome to [red]Algorna Dungeon",border_style=""))

tprint("choose a character",font="rnd-small")

class Creature:
    def __init__(object,name,max_h,current_h,status):
        object.name = name
        object.max_h = max_h
        object.current_h = current_h
        object.status = status
        
    def attack(points):
        pass
    def heal(points):
        pass
    def takeD(points):
        pass
class Mage(Creature):
    pass
class Knight:
    pass