"""
Loads Transformed Cast and Crew Data into PostgreSQL Database
Flow:
processETL.py -> loadCast()
processETL.py -> loadCrew()
"""
#####################################################################
#####################################################################
#####################################################################
from sqlalchemy.orm import Session

from Database.databaseConnection import databaseEngine
from Database.Models.person import Person
from Database.Models.movieCast import MovieCast
from Database.Models.movieCrew import MovieCrew

def loadCast(movieId,transformedCast):
    with Session(databaseEngine) as session:
        for castDict in transformedCast:
            personId=castDict["personId"]
            person=session.get(Person,personId)
            if person is None:
                person=Person(personId=personId,name=castDict["name"],profilePath=castDict["profilePath"])
                session.add(person)
            
            movieCast=session.get(MovieCast,(movieId,personId))
            if movieCast is None:
                session.add(MovieCast(movieId=movieId,personId=personId,character=castDict["character"],castOrder=castDict["castOrder"]))
        session.commit()

def loadCrew(movieId,transformedCrew):
    with Session(databaseEngine) as session:
        for crewDict in transformedCrew:
            personId=crewDict["personId"]
            person=session.get(Person,personId)
            if person is None:
                person=Person(personId=personId,name=crewDict["name"],profilePath=crewDict["profilePath"])
                session.add(person)
            
            movieCrew=session.get(MovieCrew,(movieId,personId))
            if movieCrew is None:
                session.add(MovieCrew(movieId=movieId,personId=personId,department=crewDict["department"],job=crewDict["job"]))
        session.commit()
