"""
PURPOSE:
Builds a Feature Dataset for Movies...      buildMovieFeatureDataset()
.                                                       ↓
PostgreSQL                                  getMoviesForFeatures()
    ↓                                                   ↓
Movie                                                   ↓
    ├── title                                           ↓      
    ├── englishTitle                                    ↓              
    ├── originalTitle                                   ↓              
    ├── overview                                        ↓          
    └── originalLanguage                                ↓                  
    ↓                                                   ↓
Clean Text                                  buildMovieText(movie) -> cleanText(text)
    ↓
One Feature Document per Movie              
"""
#########################################################################################################
#########################################################################################################
#########################################################################################################
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))
# root_path=Path(__file__).resolve().parent.parent.parent
# sys.path.append(str(root_path))
# sys.path.append(str(root_path/"dataIngestionPipe"))

import re

from sqlalchemy import select
from sqlalchemy.orm import Session

from dataIngestionPipe.Database.Models.movie import Movie                # type: ignore
from dataIngestionPipe.Database.databaseConnection import databaseEngine # type: ignore
#########################################################################################################
#########################################################################################################
#########################################################################################################

def getMoviesForFeatures():
    with Session(databaseEngine) as session:
        movies=session.scalars(select(Movie)).all()

    return movies


def cleanText(text):
    if text is None:
        return ""
    
    text=text.lower()
    text=re.sub(r"[^a-z0-9\s]"," ",text)
    text=re.sub(r"\s+"," ",text)
    return text.strip()


def buildMovieText(movie):
    textParts=[
        movie.title,
        movie.englishTitle,
        movie.originalTitle,
        movie.overview,
        movie.originalLanguage
    ]
    cleanedParts=[]

    for part in textParts:
        cleanedPart=cleanText(part)
        if cleanedPart:
            cleanedParts.append(cleanedPart)

    return " ".join(cleanedParts)




def buildMovieFeatureDataset():
    movies=getMoviesForFeatures()
    movieIds=[]
    movieTexts=[]

    for movie in movies:
        movieIds.append(movie.movieId)
        movieTexts.append(buildMovieText(movie))

    return movieIds,movieTexts


if __name__=="__main__":
    # Testing...
    movieIds,movieTexts=buildMovieFeatureDataset()
    print(f"Total Movies: {len(movieIds)}")

    for index in range(min(5,len(movieIds))):
        print("\nMovie ID:",movieIds[index])
        print("Features:",movieTexts[index])