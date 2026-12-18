
"""
from pathlib import Path 

    
files = []
filetree = {}

#Get files names
for item in Path.cwd().iterdir():
    files.append(str(item.absolute().name))
#iterate and split files names and extensions then append them in dictionaries
for file in files:
    i = 0
    fileparts = file.split('.')
    if len(fileparts) > 1: 
        filename = fileparts[0]
        fileext = fileparts[-1]
        filetree.setdefault(fileext, [])
        if filename in  filetree[fileext]: 
            while i < (len(fileparts)-2):# and filename not in filetree[fileext]:
                i += 1
                filename = filename + fileparts[i]
            else:   
                filetree.setdefault(fileext, []).append(filename)
        else:
           filetree.setdefault(fileext, []).append(filename) 
    else:
        filename = file.split(".")[0]
        filetree.setdefault("noext", []).append(filename)

print(filetree)
print("\n".join(filetree.get("py")))
"""

from pathlib import Path
from rich import print as rprint
from rich.panel import Panel
from rich import box

paths = []
files = []
filetree = {}

# Get path names
for item in Path.cwd().iterdir():
    paths.append(item.absolute()._raw_path)
    files.append(str(item.absolute().name))

# Classify files
for file,a in zip(files, paths):
    fileparts = file.split(".")
    fileext = fileparts[-1]
    if len(fileparts) > 1:
        filename = "".join(fileparts[:-1])
        fileext = fileparts[-1]
        #Set the category = File extension e.g py for .py files and append the file name and its path 
        filetree.setdefault(fileext, {}).setdefault(filename,a)

    else:#Create the Categorie no ext and apend the file and its path in it
        filetree.setdefault("noext", {}).setdefault(file,a)
    
    
rprint(Panel("Search a File",box=box.HORIZONTALS))



def prompt_querry():
    rprint(" - Type File name -")
    querry  = input()
    return querry



def check_file():
    querry = prompt_querry()
    found = 0
    path = None
    for i in filetree.keys():
        if querry in  filetree[i]:
            found = 1
            path = filetree[i][querry]
            break
        else:
            found = 0
    if found == 1:
        #rprint("Found")
        rprint(f"Location : {path}")
    else:
        rprint("NotFound")
        check_file()
    
check_file()
