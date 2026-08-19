"""
Transforms Raw Cast and Crew Data into Standardized Dictionaries
Flow:
processETL.py -> transformCast()
processETL.py -> transformCrew()
"""
#####################################################################
#####################################################################
#####################################################################

def transformCast(rawCastData):
    transformedCast=[]
    for cast in rawCastData:
        transformedCast.append({
            "personId":cast.get("id"),
            "name":cast.get("name"),
            "profilePath":cast.get("profile_path"),
            "character":cast.get("character"),
            "castOrder":cast.get("order")
        })
    return transformedCast

def transformCrew(rawCrewData):
    transformedCrew=[]
    for crew in rawCrewData:
        transformedCrew.append({
            "personId":crew.get("id"),
            "name":crew.get("name"),
            "profilePath":crew.get("profile_path"),
            "department":crew.get("department"),
            "job":crew.get("job")
        })
    return transformedCrew
