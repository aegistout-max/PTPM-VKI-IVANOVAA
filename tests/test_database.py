import sqlite3
import unittest

from src.database import DatabaseRepository


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.db = DatabaseRepository(":memory:")

    def test_add(self):
        self.assertTrue(self.db.add(1, "ivan", "hello"))
        self.assertEqual(self.db.get_by_id(1)["message"], "hello")

    def test_add_same_id(self):
        self.db.add(1, "ivan", "hello")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.add(1, "petr", "other")

    def test_get_by_id(self):
        self.db.add(5, "ivan", "msg")
        row = self.db.get_by_id(5)
        self.assertEqual(row["name"], "ivan")
        self.assertEqual(row["id"], 5)

    def test_get_by_id_missing(self):
        self.assertIsNone(self.db.get_by_id(99))

    def test_get_by_name(self):
        self.db.add(1, "ivan", "one")
        self.db.add(2, "ivan", "two")
        rows = self.db.get_by_name("ivan")
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1]["message"], "two")

    def test_get_by_name_missing(self):
        self.assertEqual(self.db.get_by_name("nobody"), [])

    def test_update(self):
        self.db.add(1, "ivan", "old")
        self.assertTrue(self.db.update(1, "new"))
        self.assertEqual(self.db.get_by_id(1)["message"], "new")

    def test_update_missing(self):
        with self.assertRaises(ValueError):
            self.db.update(50, "new")

    def test_delete(self):
        self.db.add(1, "ivan", "bye")
        self.assertTrue(self.db.delete(1))
        self.assertIsNone(self.db.get_by_id(1))

    def test_delete_missing(self):
        with self.assertRaises(ValueError):
            self.db.delete(50)
