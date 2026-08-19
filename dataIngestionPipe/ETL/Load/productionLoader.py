"""
Loads Transformed Production Companies and Countries Data into PostgreSQL Database
Flow:
processETL.py -> loadProductionCompanies()
processETL.py -> loadProductionCountries()
"""
#####################################################################
#####################################################################
#####################################################################
from sqlalchemy.orm import Session

from Database.databaseConnection import databaseEngine
from Database.Models.productionCompany import ProductionCompany
from Database.Models.movieProductionCompany import MovieProductionCompany
from Database.Models.productionCountry import ProductionCountry
from Database.Models.movieProductionCountry import MovieProductionCountry

def loadProductionCompanies(movieId,transformedCompanies):
    with Session(databaseEngine) as session:
        for companyDict in transformedCompanies:
            companyId=companyDict["companyId"]
            company=session.get(ProductionCompany,companyId)
            if company is None:
                company=ProductionCompany(**companyDict)
                session.add(company)
            
            movieCompany=session.get(MovieProductionCompany,(movieId,companyId))
            if movieCompany is None:
                session.add(MovieProductionCompany(movieId=movieId,companyId=companyId))
        session.commit()

def loadProductionCountries(movieId,transformedCountries):
    with Session(databaseEngine) as session:
        for countryDict in transformedCountries:
            countryCode=countryDict["countryCode"]
            country=session.get(ProductionCountry,countryCode)
            if country is None:
                country=ProductionCountry(**countryDict)
                session.add(country)
            
            movieCountry=session.get(MovieProductionCountry,(movieId,countryCode))
            if movieCountry is None:
                session.add(MovieProductionCountry(movieId=movieId,countryCode=countryCode))
        session.commit()
