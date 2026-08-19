import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
#####################################################################################################

import os
from sqlalchemy import create_engine, text
from Database.Models.base import Base

from Database.Models.genre import Genre
from Database.Models.person import Person

from Database.Models.movie import Movie
from Database.Models.movieCast import MovieCast
from Database.Models.movieCrew import MovieCrew
from Database.Models.movieGenre import MovieGenre

from Database.Models.spokenLanguage import SpokenLanguage
from Database.Models.movieSpokenLanguage import MovieSpokenLanguage

from Database.Models.productionCountry import ProductionCountry
from Database.Models.movieProductionCountry import MovieProductionCountry

from Database.Models.productionCompany import ProductionCompany
from Database.Models.movieProductionCompany import MovieProductionCompany

from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv())
######################################################################################################

databaseURL=os.getenv("DATABASE_URL")
if not databaseURL:
    raise ValueError("DATABASE_URL is not set in .env")

databaseEngine=create_engine(
    databaseURL,
    pool_pre_ping=True
)
""" What is pool_pre_ping ?
the pool_pre_ping=True 
Option Enables Connection Health checks before using a Connection from the Pool.

Why it’s Needed ?
In long-running applications, database connections in the pool can become stale 
(e.g., due to network issues, database restarts, or idle timeouts).
If your app tries to use a stale connection, 
you might get errors like "MySQL server has gone away" or "Connection reset by peer".

How it works...
1.  Before handing a connection to your application, 
    SQLAlchemy runs a lightweight test query (usually SELECT 1).
2.  If the test fails, SQLAlchemy discards that connection and creates a new one automatically.
3.  This is called pessimistic disconnect handling it assumes, 
    a connection might be bad and checks it first.
"""
Base.metadata.create_all(databaseEngine)

def testDatabaseConnection():
    try:
        with databaseEngine.connect() as connection:
            result=connection.execute(text("SELECT 1"))
            print("🟢 Database Connection Successful.")
            print("Result:",result.scalar())

    except Exception as error:
        print("🔴 Database Connection Failed.")
        print("Error:", error)


if __name__=="__main__":
    testDatabaseConnection()