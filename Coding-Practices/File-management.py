
"""
from pathlib import Path 

    
paths = []
filetree = {}

#Get Paths names
for item in Path.cwd().iterdir():
    paths.append(str(item.absolute().name))
#iterate and split files names and extensions then append them in dictionaries
for file in paths:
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

paths = []
filetree = {}

# Get path names
for item in Path.cwd().iterdir():
    paths.append(str(item.absolute().name))

# Classify files
for file in paths:
    fileparts = file.split(".")

    if len(fileparts) > 1:
        filename = "".join(fileparts[:-1])
        fileext = fileparts[-1]

        filetree.setdefault(fileext, []).append(filename)

    else:
        filetree.setdefault("noext", []).append(file)

print(filetree)
