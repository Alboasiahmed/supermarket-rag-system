import os

import psycopg
from dotenv import load_dotenv


def connect():
    load_dotenv()
    return psycopg.connect(os.environ["DATABASE_URL"])


if __name__ == "__main__":
    with connect() as conn:
        row = conn.execute("SELECT COUNT(*) FROM products").fetchone()
        print(f"products in the database: {row[0]}")