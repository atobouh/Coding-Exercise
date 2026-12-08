from rich import print as rprint
import readchar
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.columns import Columns
from rich import box

rprint(Panel.fit("Welcome to [red]Algorna Dungeon",box=box.ASCII2))
rprint(Panel.fit("choose a [green]character",border_style="scope.border"))

status = {
    "active" : ["alive","ressurected"],
    "inactive" : ["dead"]
}

# Universal Health Manager Function
def update_health(target, points, action="damage"):
    """Centralized health handler for all damage and healing actions."""
    if action == "damage":
        if points > 0:
            target.current_h -= points
            if target.current_h <= 0:
                target.current_h = 0
                target.status = "dead"
                print(f"[!] {target.name} has been defeated!")
            else:
                print(f"[!] {target.name} took {points} damage. HP: {target.current_h}/{target.max_h}") 
        else:
            print("What you trying to do Bro ???")
            
    elif action == "heal":
        if points > 0:
            target.current_h += points
            if target.current_h > target.max_h:
                target.current_h = target.max_h
            print(f"[!] {target.name} healed for {points} HP. HP: {target.current_h}/{target.max_h}")
        else:
            print("the Fuck!!!!!!")
        


class Creature:
    def __init__(self, name, max_h=100, current_h=None, status="alive"):
        self.name = name
        self.max_h = max_h
        self.current_h = current_h
        self.status = status
        if current_h is None:
            self.current_h = self.max_h
        if self.current_h > 0:
            self.status = status
        else:
            self.status = "dead"
           
    def attack(self, target, dmgp):
        if self.status in  status["active"] and target.current_h != 0:
        # Uses the universal health manager for standard attacks
            update_health(target, dmgp, "damage")
        else:
            print(f"{self.name} Can't attack Man , he reached valhala")
    
    def heal(self, points):
        # Uses the universal health manager for healing
        update_health(self, points, "heal")
        
#-------Mages--------------------
class Mage(Creature): 
    def Fireball(self, target, dmgp=150):
        if self.status == "alive":
            print(f"{self.name} casts Fireball!")
            update_health(target, dmgp, "damage")
        else:
             print(f"{self.name} Can't attack Man , he reached valhala")
            
            
#=================================

#-----Knights----------------------
class Knight(Creature):
    def gaurd(self):
        print(f"{self.name} guarded")
#=====================================        
    
#------Skeletons--------------    
class Skeleton(Creature):
    def ressurect(self):
        if self.current_h == 0 and self.status != "ressurected":
            update_health(self, 30, "heal")
            self.status = "ressurected"
            print(f"{self.name} Ressurected!")
        else:
            print("YO DONT ABUSE THE GAME MAN")
#========================================   

#------Slimes-----------
class Slime(Creature):
    def attack(self, target, dmgp):
        if self.status == "alive":
            self.heal(5) # Slime heals itself when attacking
            update_health(target, dmgp, "damage")
        else:
             print(f"{self.name} Can't attack Man , he reached valhala")
 
    


arthur = Knight("Arthur")
merlin = Mage("Merlin")
bones = Skeleton("Bones")
yolo = Slime("Yolo")

merlin.current_h = 90
merlin.heal(30)
print(merlin.current_h)

merlin.Fireball(arthur)
print(arthur.current_h)

arthur.current_h = 0
arthur.attack(merlin, 20)

bones.current_h = 0
bones.ressurect()
bones.current_h = 0
bones.ressurect()

arthur.current_h = 0
print(arthur.status)

arthur.status = "alive"
arthur.attack(merlin, -50)



bones.current_h = 0
bones.ressurect()
print(arthur.current_h , bones.current_h)
bones.attack(arthur, 20)

print("---------")
arthur.attack(bones, 100)
bones.ressurect()
arthur.attack(bones, 100)
bones.ressurect()
print("----------")
arthur.attack(merlin, 100)
print(merlin.current_h)
merlin.Fireball(arthur)
print("------")
arthur.attack(yolo, 100)
yolo.attack(arthur, 10)
print("------")
merlin.heal(-200)
print("-----")
ghost = Knight("Ghost", current_h=0)
print(ghost.status)


deta = {}
