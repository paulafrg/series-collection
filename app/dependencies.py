from typing import Annotated
from fastapi import Depends

from app.database.local import LocalDataBase
from app.database.serie_repository import SerieRepository

database = LocalDataBase()

def get_database() -> LocalDataBase:
    return database

def get_serie_database(
        local_database: Annotated[
            LocalDataBase,
            Depends(get_database)
        ]
    ) -> SerieRepository:
    return SerieRepository(local_database)