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
              
           
    def attack(self,target,dmgp):
        if target.current_h >  dmgp:
            target.current_h -= dmgp
        else: 
            target.current_h = 0
    
    def heal(self,points):
        if points > self.max_h:
            self.current_h = self.max_h
        else:
            self.current_h += points 
        
    
#-------Mages--------------------
class Mage(Creature): 
    def Fireball(self,target,dmgp=150):
        target.current_h -= dmgp
#=================================

#-----Knights----------------------
class Knight(Creature):
    def gaurd(self):
        print(f"{self.name} guarded")
#=====================================        
    
#------Skeletons--------------    
class Skeleton(Creature):
    def ressurect(self):
        if self.current_h == 0:
            self.current_h += 30
            print(f"{self.name} Ressurected!")
#========================================   

#------Slimes-----------
class Slime(Creature):
    def attack(self,target,dmgp):
        self.heal(5)
        if target.current_h >  dmgp:
            target.current_h -= dmgp
        else: 
            target.current_h = 0
    



arthur = Knight("Arthur")
merlin = Mage("Merlin")
bones = Skeleton("Bones")
yolo = Slime("Yolo")

arthur.attack(merlin,20)
print(merlin.current_h)
merlin.heal(300)
print(merlin.current_h)
arthur.attack(bones,20)
arthur.attack(bones,20)
arthur.attack(bones,20)
arthur.attack(bones,20)
arthur.attack(bones,20)
arthur.attack(bones,20)
bones.ressurect()
print(bones.current_h)
arthur.attack(yolo,20)
yolo.attack(arthur,10)
print(yolo.current_h)

#arthur.block()
#bones.attack(arthur)