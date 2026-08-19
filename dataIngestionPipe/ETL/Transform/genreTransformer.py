"""
Transforms Raw Genre Data into Standardized Dictionaries
Flow:
processETL.py -> transformGenres()
"""
#####################################################################
#####################################################################
#####################################################################

def transformGenres(rawGenreData):
    transformedGenres=[]
    for genre in rawGenreData:
        transformedGenres.append({
            "genreId":genre.get("id"),
            "name":genre.get("name")
        })
    return transformedGenres
