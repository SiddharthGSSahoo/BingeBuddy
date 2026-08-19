"""
Extracts Raw Movie Details From TMDB and Queries Missing Movie IDs
Flow:
processETL.py -> getMovieIds()
processETL.py -> getMovieDetails()
"""
#####################################################################
#####################################################################
#####################################################################
import os
import requests
from datetime import datetime,timezone,timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from Database.Models.movie import Movie
from Database.databaseConnection import databaseEngine

from dotenv import load_dotenv,find_dotenv
load_dotenv(find_dotenv())

#####################################################################
#####################################################################
#####################################################################

tmdbReadAccessToken=os.getenv("TMDB_READ_ACCESS_TOKEN")
baseURL="https://api.themoviedb.org/3"
headers={
    "accept":"application/json",
    "Authorization":f"Bearer {tmdbReadAccessToken}"
}

def getMovieIds():
    with Session(databaseEngine) as session:
        movieIds=session.query(Movie.movieId).filter(Movie.detailsFetchedAt.is_(None)).all()
    return [movieId[0] for movieId in movieIds]

def getMovieDetails(movieId):
    response=requests.get(
        f"{baseURL}/movie/{movieId}",
        headers=headers,
        params={
            "language":"en-US",
            "append_to_response":"credits,external_ids"
        },
        timeout=30
    )
    response.raise_for_status()
    return response.json()

def getMoviesForRefreshV1():
    with Session(databaseEngine) as session:
        movieIds=session.scalars(select(Movie.movieId)).all()
    return movieIds
def getMoviesForRefresh(refreshDays=7):
    refreshBefore=datetime.now(timezone.utc)-timedelta(days=refreshDays)
    with Session(databaseEngine) as session:
        movieIds=session.scalars(
            select(Movie.movieId)
            .where(
                (Movie.lastRefreshedAt.is_(None))|(Movie.lastRefreshedAt<refreshBefore)
            )
        ).all()
    return movieIds

"""
Future Implementation:
New Movie           → 1  Day
Movie < 1 Month Old → 2  Days
Movie < 1 Year  Old → 7  Days
Older Movie         → 30 Days
"""