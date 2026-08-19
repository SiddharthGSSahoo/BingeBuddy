"""
Transforms Raw Movie Data into Standardized Dictionaries
Flow:
processETL.py -> transformMovieDiscovery()
processETL.py -> transformMovieDetails()
"""
#####################################################################
#####################################################################
#####################################################################

def transformMovieDiscovery(rawMovieData):
    return {
        "movieId":rawMovieData.get("id"),
        "title":rawMovieData.get("title"),
        "originalTitle":rawMovieData.get("original_title"),
        "overview":rawMovieData.get("overview"),
        "releaseDate":rawMovieData.get("release_date") or None,
        "originalLanguage":rawMovieData.get("original_language"),
        "posterPath":rawMovieData.get("poster_path"),
        "backdropPath":rawMovieData.get("backdrop_path"),
        "tmdbRating":rawMovieData.get("vote_average"),
        "tmdbVoteCount":rawMovieData.get("vote_count"),
        "popularity":rawMovieData.get("popularity")
    }

def transformMovieDetails(rawMovieData):
    imdbId=rawMovieData.get("imdb_id")
    return {
        "runtime":rawMovieData.get("runtime"),
        "budget":rawMovieData.get("budget"),
        "revenue":rawMovieData.get("revenue"),
        "imdbId":imdbId if imdbId else None
    }

def transformMovieRefresh(rawMovieData):
    return {
        "tmdbRating": rawMovieData.get("vote_average"),
        "tmdbVoteCount": rawMovieData.get("vote_count"),
        "popularity": rawMovieData.get("popularity"),
        "revenue": rawMovieData.get("revenue"),
        "budget": rawMovieData.get("budget"),
    }
