import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category, search_by_title


class SearchTests(unittest.TestCase):
    def setUp(self):
        self.items = [
            DigitalVideoDisc("The Lion King", "Animation"),
            DigitalVideoDisc("Star Wars", "Science Fiction"),
            DigitalVideoDisc("Aladdin", "Animation"),
        ]

    def test_search_by_category_returns_matching_discs(self):
        self.assertEqual(
            [dvd.title for dvd in search_by_category(self.items, "Animation")],
            ["The Lion King", "Aladdin"],
        )

    def test_search_by_category_returns_empty_when_not_found(self):
        self.assertEqual(search_by_category(self.items, "Comedy"), [])

    def test_search_by_title(self):
        self.assertEqual(
            [dvd.title for dvd in search_by_title(self.items, "Star")],
            ["Star Wars"],
        )

    def test_search_by_title_is_case_insensitive(self):
        self.assertEqual(
            [dvd.title for dvd in search_by_title(self.items, "lion")],
            ["The Lion King"],
        )


if __name__ == "__main__":
    unittest.main()
