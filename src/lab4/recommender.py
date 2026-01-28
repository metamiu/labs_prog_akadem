class MovieCatalog:
    def __init__(self):
        self._movies = {}

    def load(self, path):
        f = open(path, "r", encoding="utf-8")
        for line in f:
            line = line.strip()
            if line == "":
                continue

            parts = line.split(",", 1)
            if len(parts) != 2:
                continue

            movie_id_text = parts[0].strip()
            title = parts[1].strip()
            if movie_id_text == "":
                continue

            movie_id = int(movie_id_text)
            self._movies[movie_id] = title
        f.close()

    def get_title(self, movie_id):
        if movie_id in self._movies:
            return self._movies[movie_id]
        return ""


class ViewingHistory:
    def __init__(self):
        self._histories = []

    def load(self, path):
        f = open(path, "r", encoding="utf-8")
        for line in f:
            line = line.strip()
            if line == "":
                continue

            parts = line.split(",")
            movies = []
            for p in parts:
                p = p.strip()
                if p == "":
                    continue
                movies.append(int(p))

            if len(movies) > 0:
                self._histories.append(movies)
        f.close()

    def get_all(self):
        return self._histories


class Recommender:
    def __init__(self, histories):
        self._histories = histories

    def recommend(self, user_movies):
        if user_movies is None:
            return None

        user_set = set()
        for m in user_movies:
            user_set.add(m)

        user_count = len(user_set)
        if user_count == 0:
            return None

        suitable_histories = []
        for h in self._histories:
            matched = set()
            for movie_id in h:
                if movie_id in user_set:
                    matched.add(movie_id)

            overlap = len(matched)
            if overlap * 2 >= user_count:
                suitable_histories.append(h)

        counts = {}
        for h in suitable_histories:
            for movie_id in h:
                if movie_id in user_set:
                    continue
                if movie_id in counts:
                    counts[movie_id] = counts[movie_id] + 1
                else:
                    counts[movie_id] = 1

        if len(counts) == 0:
            return None

        best_id = None
        best_count = -1
        for movie_id in counts:
            c = counts[movie_id]
            if c > best_count:
                best_count = c
                best_id = movie_id

        return best_id


def parse_movie_ids(text):
    text = text.strip()
    if text == "":
        return []
    parts = text.split(",")
    result = []
    for p in parts:
        p = p.strip()
        if p == "":
            continue
        result.append(int(p))
    return result
