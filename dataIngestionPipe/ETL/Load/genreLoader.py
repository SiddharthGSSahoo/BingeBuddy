"""
Loads Transformed Genre Data into PostgreSQL Database
Flow:
processETL.py -> loadGenres()
"""
#####################################################################
#####################################################################
#####################################################################
from sqlalchemy.orm import Session

from Database.databaseConnection import databaseEngine
from Database.Models.genre import Genre
from Database.Models.movieGenre import MovieGenre

def loadGenres(movieId,transformedGenres):
    with Session(databaseEngine) as session:
        for genreDict in transformedGenres:
            genreId=genreDict["genreId"]
            genre=session.get(Genre,genreId)
            if genre is None:
                genre=Genre(**genreDict)
                session.add(genre)
            
            movieGenre=session.get(MovieGenre,(movieId,genreId))
            if movieGenre is None:
                session.add(MovieGenre(movieId=movieId,genreId=genreId))
        session.commit()
