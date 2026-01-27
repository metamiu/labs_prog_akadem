import unittest
import tempfile
import os

from lab4.recommender import MovieCatalog, ViewingHistory, Recommender, parse_movie_ids


def write_temp_file(content):
    fd, path = tempfile.mkstemp()
    os.close(fd)

    f = open(path, "w", encoding="utf-8")
    f.write(content)
    f.close()

    return path


class RecommenderTests(unittest.TestCase):
    def test_parse_movie_ids(self):
        self.assertEqual(parse_movie_ids(""), [])
        self.assertEqual(parse_movie_ids("  "), [])
        self.assertEqual(parse_movie_ids("1, 2,3"), [1, 2, 3])

    def test_load_catalog(self):
        movies_content = (
            "1,Мстители: Финал\n"
            "2,Хатико\n"
            "3,Дюна\n"
        )
        path = write_temp_file(movies_content)

        catalog = MovieCatalog()
        catalog.load(path)

        self.assertEqual(catalog.get_title(1), "Мстители: Финал")
        self.assertEqual(catalog.get_title(2), "Хатико")
        self.assertEqual(catalog.get_title(999), "")

        os.remove(path)

    def test_load_history(self):
        history_content = (
            "2,1,3\n"
            "1,4,3\n"
            "2,2,2,2,2,3\n"
        )
        path = write_temp_file(history_content)

        history = ViewingHistory()
        history.load(path)

        all_hist = history.get_all()
        self.assertEqual(len(all_hist), 3)
        self.assertEqual(all_hist[0], [2, 1, 3])
        self.assertEqual(all_hist[2], [2, 2, 2, 2, 2, 3])

        os.remove(path)

    def test_example_from_statement(self):
        movies_content = (
            "1,Мстители: Финал\n"
            "2,Хатико\n"
            "3,Дюна\n"
            "4,Унесенные призраками\n"
        )
        history_content = (
            "2,1,3\n"
            "1,4,3\n"
            "2,2,2,2,2,3\n"
        )

        movies_path = write_temp_file(movies_content)
        history_path = write_temp_file(history_content)

        catalog = MovieCatalog()
        catalog.load(movies_path)

        history = ViewingHistory()
        history.load(history_path)

        recommender = Recommender(history.get_all())

        user_movies = parse_movie_ids("2,4")
        rec_id = recommender.recommend(user_movies)

        self.assertEqual(rec_id, 3)
        self.assertEqual(catalog.get_title(rec_id), "Дюна")

        os.remove(movies_path)
        os.remove(history_path)

    def test_duplicates_in_other_history_do_not_inflate_overlap(self):
        histories = [
            [1, 1, 1, 1, 1],  
            [1, 2, 9]         
        ]
        recommender = Recommender(histories)

        rec_id = recommender.recommend([1, 2, 3])
        self.assertEqual(rec_id, 9)

    def test_user_input_duplicates_do_not_break_threshold(self):
        histories = [
            [1, 9],
            [2, 9],
            [3, 9]
        ]
        recommender = Recommender(histories)

        rec_id = recommender.recommend([1, 1, 2, 3])
        self.assertEqual(rec_id, None)

    def test_no_recommendation(self):
        histories = [
            [1, 2],
            [2, 1]
        ]
        recommender = Recommender(histories)

        self.assertEqual(recommender.recommend([1, 2]), None)


if __name__ == "__main__":
    unittest.main()
