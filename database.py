import sqlite3


DATABASE_NAME = "student_support.db"


def create_database():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS faqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            rating INTEGER,
            comment TEXT
        )
    """)

    connection.commit()
    connection.close()


def insert_faq(category, question, answer):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO faqs (category, question, answer)
        VALUES (?, ?, ?)
    """, (category, question, answer))

    connection.commit()
    connection.close()


def get_all_faqs():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, category, question, answer
        FROM faqs
    """)

    data = cursor.fetchall()

    connection.close()

    return data


def save_feedback(question, answer, rating, comment):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO feedback
        (question, answer, rating, comment)
        VALUES (?, ?, ?, ?)
    """, (question, answer, rating, comment))

    connection.commit()
    connection.close()