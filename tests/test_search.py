import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_title


class SearchTests(unittest.TestCase):
    def test_search_by_title_is_case_insensitive(self):
        items = [DigitalVideoDisc("The Lion King")]
        self.assertEqual(
            [dvd.title for dvd in search_by_title(items, "lion")],
            ["The Lion King"],
        )


if __name__ == "__main__":
    unittest.main()
