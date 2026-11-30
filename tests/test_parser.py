import os
import unittest

from src.database import DatabaseRepository
from src.parser import ForumParser


class TestParser(unittest.TestCase):

    def setUp(self):
        path = os.path.join(os.path.dirname(__file__), "fixture.html")
        with open(path, encoding="utf-8") as f:
            self.html = f.read()
        self.parser = ForumParser()
        self.posts = self.parser.parse_html(self.html)

    def test_parse_fixture(self):
        self.assertGreater(len(self.posts), 1)
        self.assertIsInstance(self.posts[0]["id"], int)
        self.assertTrue(self.posts[0]["name"])
        self.assertIsInstance(self.posts[0]["message"], str)

    def test_post_2060199(self):
        post = None
        for item in self.posts:
            if item["id"] == 2060199:
                post = item
        self.assertIsNotNone(post)
        self.assertIn("ёбаными", post["message"])
        self.assertTrue(post["name"])

    def test_save_posts(self):
        db = DatabaseRepository(":memory:")
        self.parser.save_to_db(self.posts, db)
        for post in self.posts:
            saved = db.get_by_id(post["id"])
            self.assertEqual(saved["name"], post["name"])
            self.assertEqual(saved["message"], post["message"])

    def test_save_found_post(self):
        post = None
        for item in self.posts:
            if item["id"] == 2060199:
                post = item
        db = DatabaseRepository(":memory:")
        self.parser.save_to_db([post], db)
        saved = db.get_by_id(2060199)
        self.assertIn("ёбаными", saved["message"])
        self.assertEqual(saved["name"], post["name"])

    def test_posts_have_text(self):
        for post in self.posts:
            self.assertIsInstance(post["id"], int)
            self.assertTrue(post["name"])
            self.assertIsInstance(post["message"], str)
