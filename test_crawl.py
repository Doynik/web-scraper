import unittest
from crawl import normalise_url


class TestCrawl(unittest.TestCase):
    def test_normalize_url(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = normalise_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_http(self):
        input_url = "http://www.boot.dev/blog/path"
        actual = normalise_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_https(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = normalise_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_trailing_slash_http(self):
        input_url = "http://www.boot.dev/blog/path/"
        actual = normalise_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_trailing_slash_https(self):
        input_url = "https://www.boot.dev/blog/path/"
        actual = normalise_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_trailing_hash(self):
            input_url = "https://www.boot.dev/blog/path/#"
            actual = normalise_url(input_url)
            expected = "www.boot.dev/blog/path"
            self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()