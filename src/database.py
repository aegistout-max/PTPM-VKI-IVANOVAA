import sqlite3


class DatabaseRepository:

    def __init__(self, db_file):
        self.conn = sqlite3.connect(db_file)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                message TEXT NOT NULL
            )
            """
        )
        self.conn.commit()

    def get_by_id(self, comment_id):
        row = self.conn.execute(
            "SELECT id, name, message FROM comments WHERE id = ?",
            (comment_id,),
        ).fetchone()
        if row is None:
            return None
        return {"id": row[0], "name": row[1], "message": row[2]}

    def get_by_name(self, username):
        rows = self.conn.execute(
            "SELECT id, name, message FROM comments WHERE name = ?",
            (username,),
        ).fetchall()
        result = []
        for row in rows:
            result.append({"id": row[0], "name": row[1], "message": row[2]})
        return result

    def add(self, comment_id, username, message):
        if not isinstance(comment_id, int):
            raise TypeError
        if not isinstance(username, str) or not isinstance(message, str):
            raise TypeError
        if len(username) > 256 or len(message) > 8096:
            raise ValueError
        self.conn.execute(
            "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
            (comment_id, username, message),
        )
        self.conn.commit()
        return True

    def update(self, comment_id, new_message):
        if len(new_message) > 8096:
            raise ValueError
        cur = self.conn.execute(
            "UPDATE comments SET message = ? WHERE id = ?",
            (new_message, comment_id),
        )
        self.conn.commit()
        if cur.rowcount == 0:
            raise ValueError
        return True

    def delete(self, comment_id):
        cur = self.conn.execute(
            "DELETE FROM comments WHERE id = ?",
            (comment_id,),
        )
        self.conn.commit()
        if cur.rowcount == 0:
            raise ValueError
        return True
