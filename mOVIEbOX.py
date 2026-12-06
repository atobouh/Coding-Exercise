#The Brief
#Create a Python script that stores at least two movies
 #in a dictionary. Each movie needs a title,
  #a release year, and a list of cast members. 
  #Write the code to loop through your dictionary
   #so it prints out the movie title and then lists each actor
   # underneath it.

#One Piece of Advice
#Dictionaries can hold lists inside them as values.
# When your main loop accesses that list,
 # treat it just like any other list you've worked with you might just need a second loop nested inside your first on    title: "abigail"

box = {
    1:{
        "title":"Abigail",
        "year":2024,
        "cast": ["john","bill","jonas"]
    },
    2:{
        "title":"Scream",
        "year":2022,
        "cast": ["johny","billy","jonay"]
        
    }
}

print(box.items())

def movieboxer(sample):
    i = 1
    for key , movie in sample.items():
        print(f"\n---Movie {i} Infos---")
        print(movie.get("title"))
        print(movie.get("year"))
        print(f"Cast: {', '.join(movie.get('cast'))}")
        i += 1
    
movieboxer(box)