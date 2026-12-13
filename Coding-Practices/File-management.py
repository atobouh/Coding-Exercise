from pathlib import Path 

    
paths = []
filetree = {}

#Get Paths names
for item in Path.cwd().iterdir():
    paths.append(str(item.absolute().name))
#iterate and split files names and extensions then append them in dictionaries
for file in paths:
    filename = file.split(".")[0]
    fileext = file.split(".")[1]
    filetree.setdefault(fileext, []).append(filename)

print(filetree)
print("\n".join(filetree.get("py")))
