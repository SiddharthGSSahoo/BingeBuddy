"""
Main Orchestrator for the ETL Pipeline
PIPELINES & FLOW:
runDiscoveryPipeline() -> Extract/Transform/Load Discovery Data
runDiscoveryPipeline()
        │
        └── New Movies

runDetailsPipeline() -> Extract/Transform/Load Details Data
runDetailsPipeline()
        │
        └── Missing Details

runRefreshPipeline() -> Extract/Transform/Load Refresh Data
runRefreshPipeline()
        │
        └── Existing Movie Data
             │
             ├── Rating
             ├── Vote Count
             ├── Popularity
             ├── Revenue
             └── Other Changing Data
"""
"""
processETL.py
│
├── runDiscoveryPipeline()
│   ├── Extract      → TMDB
│   ├── Transform    → movieTransformer
│   └── Load         → movieLoader
│
└── runDetailsPipeline()
    ├── Extract      → movieDetails
    ├── Transform
    │   ├── Movie
    │   ├── Genres
    │   ├── Cast
    │   ├── Crew
    │   ├── Companies
    │   ├── Countries
    │   └── Languages
    │
    └── Load
        ├── Movie
        ├── Genres
        ├── Cast
        ├── Crew
        ├── Companies
        ├── Countries
        └── Languages
"""
#####################################################################
#####################################################################
#####################################################################
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

import time
import requests

from ETL.Extract.movieDiscovery import getMoviesByYear
from ETL.Extract.movieDetails import getMovieIds,getMovieDetails
from ETL.Extract.movieDetails import getMoviesForRefresh

from ETL.Transform.movieTransformer import transformMovieDiscovery,transformMovieDetails
from ETL.Transform.genreTransformer import transformGenres
from ETL.Transform.creditTransformer import transformCast,transformCrew
from ETL.Transform.productionTransformer import transformProductionCompanies,transformProductionCountries
from ETL.Transform.languageTransformer import transformSpokenLanguages
from ETL.Transform.movieTransformer import transformMovieRefresh

from ETL.Load.movieLoader import loadDiscoveredMovies,loadMovieDetails
from ETL.Load.genreLoader import loadGenres
from ETL.Load.creditLoader import loadCast,loadCrew
from ETL.Load.productionLoader import loadProductionCompanies,loadProductionCountries
from ETL.Load.languageLoader import loadSpokenLanguages
from ETL.Load.movieLoader import loadMovieRefresh
#####################################################################
#####################################################################
#####################################################################

def runDiscoveryPipeline(startYear,endYear):
    startIndex=1
    for year in range(startYear,endYear-1,-1):
        print(f"\nFetching Movies From {year}...")
        
        firstPage=getMoviesByYear(year,1)
        totalPages=firstPage.get("total_pages",1)
        print(f"Total Pages: {totalPages}")
        
        for page in range(1,totalPages+1):
            data=firstPage if page==1 else getMoviesByYear(year,page)
            rawMovies=data.get("results",[])
            
            transformedMovies=[]
            for rawMovie in rawMovies:
                transformedMovies.append(transformMovieDiscovery(rawMovie))
            
            loadDiscoveredMovies(transformedMovies)
            print(f"{startIndex:<3}. Year: {year:<4} | Page: {page}/{totalPages} | Movies: {len(rawMovies):>8}")
            startIndex+=1

def runDetailsPipeline(batchSize=20):
    movieIds=getMovieIds()
    totalMovies=len(movieIds)
    print(f"Total Movies: {totalMovies}")
    
    for startIndex in range(0,totalMovies,batchSize):
        batchMovieIds=movieIds[startIndex:startIndex+batchSize]
        
        for movieId in batchMovieIds:
            try:
                # Extract...
                rawDetails=getMovieDetails(movieId)
                
                # Transform...
                transformedDetails=transformMovieDetails(rawDetails)
                transformedGenres=transformGenres(rawDetails.get("genres",[]))
                transformedCast=transformCast(rawDetails.get("credits",{}).get("cast",[]))
                transformedCrew=transformCrew(rawDetails.get("credits",{}).get("crew",[]))
                transformedCompanies=transformProductionCompanies(rawDetails.get("production_companies",[]))
                transformedCountries=transformProductionCountries(rawDetails.get("production_countries",[]))
                transformedLanguages=transformSpokenLanguages(rawDetails.get("spoken_languages",[]))
                
                # Load...
                loadGenres(movieId,transformedGenres)
                loadCast(movieId,transformedCast)
                loadCrew(movieId,transformedCrew)
                loadProductionCompanies(movieId,transformedCompanies)
                loadProductionCountries(movieId,transformedCountries)
                loadSpokenLanguages(movieId,transformedLanguages)
                loadMovieDetails(movieId,transformedDetails) # Loading this at Last to set detailsFetchedAt...
                
                print(f"SUCCESS | Movie ID: {movieId}")
            except requests.RequestException as error:
                print(f"FAILED  | Movie ID: {movieId} | {error}")
            
            time.sleep(0.1)
        
        processedMovies=min(startIndex+batchSize,totalMovies)
        print(f"Processed: {processedMovies}/{totalMovies}")

def runRefreshPipeline(batchSize=100):
    """
    runRefreshPipeline()
        │
        ▼
    getMoviesForRefresh()
        │
        ▼
    movieId List
        │
        ▼
    getMovieDetails(movieId)
        │
        ▼
    transformMovieRefresh()
        │
        ▼
    loadMovieRefresh()
        │
        ▼
    PostgreSQL
    """
    movieIds=getMoviesForRefresh()
    totalMovies=len(movieIds)
    print(f"Total Movies To Refresh: {totalMovies}")

    for startIndex in range(0,totalMovies,batchSize):
        batchMovieIds=movieIds[startIndex:startIndex+batchSize]

        for movieId in batchMovieIds:
            try:
                # Extract
                rawMovieData=getMovieDetails(movieId)
                # Transform
                transformedMovie=transformMovieRefresh(rawMovieData)
                # Load
                loadMovieRefresh(movieId,transformedMovie)

                print(f"REFRESH SUCCESS | Movie ID: {movieId}")
            except requests.RequestException as error:
                print(f"REFRESH FAILED  | Movie ID: {movieId} | {error}")
            except Exception as error:
                print(f"REFRESH ERROR   | Movie ID: {movieId} | {error}")
            time.sleep(0.1)

        processedMovies=min(startIndex+batchSize,totalMovies)
        print(f"Refresh Progress: {processedMovies}/{totalMovies}")

#####################################################################
#####################################################################
#####################################################################
if __name__=="__main__":
    # runDiscoveryPipeline(startYear=2026,endYear=2025)
    # runDetailsPipeline(batchSize=100)
    # runRefreshPipeline(batchSize=100)
    pass
