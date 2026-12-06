from rich import print as rprint
import readchar
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.columns import Columns
from rich import box

rprint(Panel.fit("Welcome to [red]Algorna Dungeon",box=box.ASCII2))

rprint(Panel.fit("choose a [green]character",border_style="scope.border"))



class Creature:
    def __init__(self, name, max_h=100, current_h=None, status="alive"):
        self.name = name
        self.max_h = max_h
        # You must assign the returned value back to self.current_h!
        self.current_h = current_h
        self.status = status
        if current_h == None:
            self.current_h = self.max_h
           
    def attack(target,points):
        target.current_h -= points
    def heal(points):
        pass
    def takeD(points):
        pass
    
#Mages
class Mage(Creature):
    pass
class Knight(Creature):
    def gaurd(self):
        print(f"{self.name} guarded")
    def attack(self,target,dmg):
       target.current_h -= dmg
        
        
class Skeleton(Creature):
    pass
    
    
harold = Mage("Harold",100,100,"alive")
print(harold.name)


arthur = Knight("Arthur")
merlin = Mage("Merlin")
bones = Skeleton("Bones")

arthur.attack(merlin,20)
print(merlin.current_h)
#arthur.block()
#bones.attack(arthur)