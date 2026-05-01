import sqlite3
from contextlib import contextmanager

class LocalDataBase():
    def __init__(self, file_name='series.db'):
        self.file_name = file_name
        self.start_database()

    @contextmanager
    def connect(self):
        connection = sqlite3.connect(self.file_name)
        try:
            yield connection
            connection.commit()
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            connection.close()

    def start_database(self):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                '''
                CREATE TABLE IF NOT EXISTS series (
                id INTERGER PRIMARY KEY,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                year_released INTEGER NOT NULL,
                seasons INTEGER NOT NULL
                )
                '''
            )
