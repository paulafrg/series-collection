from pydantic import BaseModel, PositiveInt

class Serie(BaseModel):
    _id: int
    title: str
    genre: str
    year_released: int
    seasons: PositiveInt

class SerieCreateUpdate(BaseModel):
    title: str
    genre: str
    year_released: int
    seasons: PositiveInt

class SerieResponse(BaseModel):
    message: str
    serie: Serie