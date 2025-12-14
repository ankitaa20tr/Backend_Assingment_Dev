import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def test_connection():
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()


        cursor.execute("SELECT 1;")
        result = cursor.fetchone()

        print("Connected to PostgreSQL/NeonDB")
        print("Query result:", result)

        cursor.close()
        conn.close()

    except Exception as e:
        print("Connection failed")
        print(e)


if __name__ == "__main__":
    test_connection()
