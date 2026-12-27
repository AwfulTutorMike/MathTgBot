from aiohttp import request

from internal.domain.model.entity import User, Attempt
from internal.repository.repository import Repository
import psycopg

class PostgresRepository(Repository):
    def __init__(self, conn: str):
        self.conn = psycopg.connect(conn)

    def registrate_user(self, user: User):
        request = """
            INSERT INTO users (tg_id, name, created_at)
            VALUES (%s, %s, %s)
        """
        with self.conn.cursor() as cur:
            cur.execute(request, (user.tg_id, user.name, user.created_at))
        self.conn.commit()

    def score_user_try(self, attempt: Attempt):
        request = """
            INSERT INTO attempts (user_tg_id, user_verdict, timestamp, example, answer)
            VALUES (%s, %s, %s, %s, %s)
        """

        with self.conn.cursor() as cur:
            cur.execute(request, (
                attempt.user.tg_id,
                attempt.verdict.name,
                attempt.timestamp,
                attempt.example,
                attempt.answer
            ))
        self.conn.commit()

    def get_user_by_tg_id(self, tg_id: int) -> User | None:
        request = """
            SELECT tg_id, name, created_at
            FROM users
            WHERE tg_id = %s
        """
        with self.conn.cursor() as cur:
            cur.execute(request, (tg_id,))
            row = cur.fetchone()

        if row is None:
            return None

        return User(tg_id=row[0], name=row[1], created_at=row[2])

    def get_user_tries(self, user: User) -> list[Attempt]:
        request = """
            SELECT *  
            FROM attempts
            WHERE user_tg_id = %s
        """

        with self.conn.cursor() as cur:
            cur.execute(request, (user.tg_id,))
            row = cur.fetchall()

        return row

    def clear_by_tg_id(self, tg_id: int):
        request_1 = """
            DELETE FROM attempts
            WHERE user_tg_id = %s;
        """

        request_2 = """
            DELETE FROM users
            WHERE tg_id = %s;
        """

        with self.conn.cursor() as cur:
            cur.execute(request_1, (tg_id,))
            cur.execute(request_2, (tg_id,))

