def add_movie(movie_title, available_movies):
    if movie_title not in available_movies:
        available_movies.append(movie_title)
def search_movie(movie_title, available_movies):
    if movie_title in available_movies:
        print("'"+movie_title+"' is available in the collection.")       
    else:    
        print("'"+movie_title+"' is available in the coolection.")
def view_movies (available_movies):    
    print("Available movies:", available_movies)
available_movies=['The Matrix', 'Interstellar', 'The Godfather']
view_movies (available_movies)
add_movie('Inception', available_movies)
view_movies (available_movies)
search_movie('The Matrix', available_movies)
search_movie('Inception', available_movies)