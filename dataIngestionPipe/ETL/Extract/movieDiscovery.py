"""
Extracts Raw Movie Discovery Data From TMDB
Flow:
processETL.py -> getMoviesByYear()
"""
#####################################################################
#####################################################################
#####################################################################
import os
import requests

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

def getMoviesByYear(year,page,sortBy="vote_count.desc"):
    URL=f"{baseURL}/discover/movie"
    params={
        "primary_release_year":year,
        "sort_by":sortBy,
        "page":page,
        "include_adult":False,
        "include_video":False,
        "region":"IN"
    }
    response=requests.get(
        URL,
        headers=headers,
        params=params,
        timeout=30
    )
    response.raise_for_status()
    return response.json()