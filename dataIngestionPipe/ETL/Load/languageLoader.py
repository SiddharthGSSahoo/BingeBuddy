"""
Loads Transformed Spoken Languages Data into PostgreSQL Database
Flow:
processETL.py -> loadSpokenLanguages()
"""
#####################################################################
#####################################################################
#####################################################################
from sqlalchemy.orm import Session

from Database.databaseConnection import databaseEngine
from Database.Models.spokenLanguage import SpokenLanguage
from Database.Models.movieSpokenLanguage import MovieSpokenLanguage

def loadSpokenLanguages(movieId,transformedLanguages):
    with Session(databaseEngine) as session:
        for langDict in transformedLanguages:
            languageCode=langDict["languageCode"]
            language=session.get(SpokenLanguage,languageCode)
            if language is None:
                language=SpokenLanguage(**langDict)
                session.add(language)
            
            movieLanguage=session.get(MovieSpokenLanguage,(movieId,languageCode))
            if movieLanguage is None:
                session.add(MovieSpokenLanguage(movieId=movieId,languageCode=languageCode))
        session.commit()
