from recommender import MovieCatalog, ViewingHistory, Recommender, parse_movie_ids

MOVIES_FILE_PATH = "src/lab4/movies.txt"
HISTORY_FILE_PATH = "src/lab4/history.txt"


def main():
    catalog = MovieCatalog()
    catalog.load(MOVIES_FILE_PATH)

    history = ViewingHistory()
    history.load(HISTORY_FILE_PATH)

    recommender = Recommender(history.get_all())

    user_input = input()
    user_movies = parse_movie_ids(user_input)

    recommended_id = recommender.recommend(user_movies)
    if recommended_id is None:
        print("")
        return

    title = catalog.get_title(recommended_id)
    print(title)


if __name__ == "__main__":
    main()
