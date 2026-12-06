movie = {
    'title': 'Life of Brian',
    'year': 1979,
    'cast': ['John', 'Eric', 'Michael', 'George', 'Terry']
}

for key, value in movie.items():
    if key == 'cast':
        print(f"{key}:")
        for actor in value:
            print(f"  - {actor}")
    else:
        print(f"{key}: {value}\n")