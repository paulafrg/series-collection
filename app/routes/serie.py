from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from fastapi.requests import Request

from app.models.serie import Serie, SerieCreateUpdate, SerieResponse
from app.database.serie_repository import SerieRepository
from app.dependencies import get_serie_database

router = APIRouter(
    prefix = "/series"
)

@router.get("/", response_model= list[Serie])
async def list_series(
    
    serie_repository: Annotated[
        SerieRepository,
        Depends(get_serie_database)
    ]
    ):
    """
    ----LIST ALL SERIES----
    - Find all series in the database
    - No filter
    """
    return await serie_repository.list_series()

@router.get("/{serie_title}", response_model= Serie | None)
async def list_series(
    serie_repository: Annotated[
        SerieRepository,
        Depends(get_serie_database)
    ],
    serie_title: str
    ):
    """
    ----FIND A SERIE BY ITS TITLE----
    - Search one serie in the database by its title
    - Search is not case sensitive
    """
    title_search = serie_title.lower().replace(' ','-')
    title = await serie_repository.get_serie(title_search)
    if not title:
        raise HTTPException(
            status_code=404,
            detail= {"error":"Title not found."}
        )
    return title

@router.post("/", response_model=SerieResponse, status_code=201)
async def add_serie(
    serie_repository: Annotated[
        SerieRepository,
        Depends(get_serie_database)
    ],
    serie: SerieCreateUpdate
    ):
    """
    ----ADD A NEW SERIE----
    - Add a new serie to the database
    - Series need to be released after the year 1900
    - Seasons only accept postive integers
    """
    new_serie = await serie_repository.add_serie(serie)
    message = "Serie registration sucessful"
    return SerieResponse(message=message,serie=new_serie)

@router.delete("/{serie_title}", status_code=204)
async def delete_serie(
    serie_repository: Annotated[
        SerieRepository,
        Depends(get_serie_database)
    ],
    serie_title: str
    ):
    """
    ----DELETE A SERIE BY ITS TITLE----
    - Delete one serie in the database by its title
    - Search is not case sensitive
    """
    title_search = serie_title.lower().replace(' ','-')
    success = await serie_repository.delete_serie(title_search)
    if not success:
        raise HTTPException(
            status_code=404,
            detail= {"error":"Title not found."}
        )