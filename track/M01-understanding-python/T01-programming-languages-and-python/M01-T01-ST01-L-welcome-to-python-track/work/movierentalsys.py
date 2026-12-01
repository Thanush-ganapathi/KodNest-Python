def add_movie(title,available_movies):
    available_movies.append(title)

def search_movie(title,available_movies):
    if title in available_movies:
        print(f"{title} is present")
    else:
        print(f"Sorry,{title} is not present")

def view_movie(available_movies):
    print("available movies:",available_movies)

available_movies=['the matrix','intestellar','the godfather']
view_movie(available_movies)
add_movie('the godfather',available_movies)
view_movie(available_movies)
search_movie('the matrix',available_movies)
search_movie('dhoom',available_movies)