"""
Loads Transformed Movie Data into PostgreSQL Database
Flow:
processETL.py -> loadDiscoveredMovies()
processETL.py -> loadMovieDetails()
"""
#####################################################################
#####################################################################
#####################################################################
from datetime import datetime,timezone
from sqlalchemy.orm import Session

from Database.databaseConnection import databaseEngine
from Database.Models.movie import Movie

#####################################################################
#####################################################################
#####################################################################
def loadDiscoveredMovies(transformedMoviesList):
    with Session(databaseEngine) as session:
        for movieDict in transformedMoviesList:
            existingMovie=session.get(Movie,movieDict["movieId"])
            if existingMovie is None:
                movie=Movie(**movieDict)
                session.add(movie)
            else:
                for key,value in movieDict.items():
                    setattr(existingMovie,key,value)
        session.commit()

def loadMovieDetails(movieId,transformedDetails):
    currentTime=datetime.now(timezone.utc)
    with Session(databaseEngine) as session:
        movie=session.get(Movie,movieId)
        if movie is not None:
            for key,value in transformedDetails.items():
                setattr(movie,key,value)
            movie.detailsFetchedAt=currentTime
            session.commit()

def loadMovieRefreshV1(movieId,transformedMovie):
    with Session(databaseEngine) as session:
        movie=session.get(Movie,movieId)
        if movie is None:
            return

        movie.tmdbRating=transformedMovie["tmdbRating"]
        movie.tmdbVoteCount=transformedMovie["tmdbVoteCount"]
        movie.popularity=transformedMovie["popularity"]
        movie.revenue=transformedMovie["revenue"]
        movie.budget=transformedMovie["budget"]
        movie.updatedAt=datetime.now(timezone.utc)
        session.commit()
def loadMovieRefresh(movieId,transformedMovie):
    with Session(databaseEngine) as session:
        movie=session.get(Movie,movieId)
        if movie is None:
            return

        movie.tmdbRating=transformedMovie["tmdbRating"]
        movie.tmdbVoteCount=transformedMovie["tmdbVoteCount"]
        movie.popularity=transformedMovie["popularity"]
        movie.revenue=transformedMovie["revenue"]
        movie.budget=transformedMovie["budget"]

        currentTime=datetime.now(timezone.utc)
        movie.updatedAt=currentTime
        movie.lastRefreshedAt=currentTime
        session.commit()