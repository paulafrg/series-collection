from fastapi import HTTPException

from app.database.local import LocalDataBase
from app.models.serie import Serie, SerieCreateUpdate

class SerieRepository:
    def __init__(self, database: LocalDataBase):
        self.db = database

    async def list_series(self) -> list[Serie]:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT id, title, genre, year_released, seasons FROM series"
                )
            rows = cursor.fetchall()

            series = [
                Serie(_id=row[0], title=row[1], genre=row[2], year_released=row[3], seasons=row[4])
                for row in rows
            ]
            return series
    
    async def get_serie(self, serie_title: str) -> Serie | None:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT * FROM series WHERE REPLACE(LOWER(title),' ', '-') = ?",
                (serie_title,)
            )
            row = cursor.fetchone()
            if row:
                return Serie(_id=row[0], title=row[1], genre=row[2], year_released=row[3], seasons=row[4])
            return None
        
    async def add_serie(self, serie: SerieCreateUpdate) -> Serie:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO series (title, genre, year_released, seasons) VALUES (?, ?, ? , ?)",
                (serie.title, serie.genre, serie.year_released, serie.seasons,) 
            )
            serie_id = cursor.lastrowid
            if serie.year_released <= 1900:
                raise HTTPException(
                    status_code=400,
                    detail= {"error":"Release data must be newer than 1900."}
                )
            return Serie(_id= serie_id, title=serie.title, genre=serie.genre, year_released=serie.year_released, seasons=serie.seasons)
            
    async def delete_serie(self, serie_title: str) -> bool:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "DELETE FROM series WHERE REPLACE(LOWER(title), ' ', '-') = ? ",
                (serie_title,)
            )
            return cursor.rowcount > 0