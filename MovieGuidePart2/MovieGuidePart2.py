# Elijah Figaro
# CIS 261
# Movie Guide Part 2


import os

MOVIES_FILE = "movies.txt"
DEFAULT_MOVIES = [
    "Cat on a Hot Tin Roof",
    "On the Waterfront",
    "Monty Python and the Holy Grail",
]


def ensure_movies_file_exists(path: str) -> None:
    """Create the file with default movies if it does not exist or is empty."""
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        write_movies(path, DEFAULT_MOVIES)


def load_movies(path: str) -> list:
    """Read movie titles from file and return as a list (strip newlines)."""
    movies = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                title = line.rstrip("\n")
                if title:
                    movies.append(title)
    except FileNotFoundError:
        ensure_movies_file_exists(path)
        movies = DEFAULT_MOVIES.copy()
    return movies


def write_movies(path: str, movies: list) -> None:
    """Write the list of movies back to the file (one per line)."""
    with open(path, "w", encoding="utf-8") as f:
        for title in movies:
            f.write(f"{title}\n")


def display_menu() -> None:
    print("The Movie List program")
    print()
    print("COMMAND MENU")
    print("list - List all movies")
    print("add  - Add a movie")
    print("del  - Delete a movie")
    print("exit - Exit program")
    print()


def list_movies(movies: list) -> None:
    """Display movies numbered starting at 1. If none, show a short message."""
    if not movies:
        print("No movies in the list.")
        print()
        return
    for i, title in enumerate(movies, start=1):
        print(f"{i}. {title}")
    print()


def add_movie(movies: list, path: str) -> None:
    title = input("Movie: ").strip()
    if not title:
        print("No title entered. Movie not added.")
        print()
        return
    movies.append(title)
    write_movies(path, movies)
    print(f"{title} was added.")
    print()
    list_movies(movies)


def delete_movie(movies: list, path: str) -> None:
    number_str = input("Number: ").strip()
    try:
        number = int(number_str)
    except ValueError:
        print("Invalid movie number.")
        print()
        return

    if number < 1 or number > len(movies):
        print("Invalid movie number.")
        print()
        return

    removed = movies.pop(number - 1)
    write_movies(path, movies)
    print(f"{removed} was deleted.")
    print()
    list_movies(movies)


def main() -> None:
    ensure_movies_file_exists(MOVIES_FILE)
    movies = load_movies(MOVIES_FILE)

    display_menu()

    while True:
        command = input("Command: ").strip().lower()
        if command == "list":
            list_movies(movies)
        elif command == "add":
            add_movie(movies, MOVIES_FILE)
        elif command == "del":
            delete_movie(movies, MOVIES_FILE)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.")
            print()


if __name__ == "__main__":
    main()

