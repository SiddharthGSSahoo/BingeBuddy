"""
Transforms Raw Spoken Languages Data into Standardized Dictionaries
Flow:
processETL.py -> transformSpokenLanguages()
"""
#####################################################################
#####################################################################
#####################################################################

def transformSpokenLanguages(rawLanguageData):
    transformedLanguages=[]
    for language in rawLanguageData:
        transformedLanguages.append({
            "languageCode":language.get("iso_639_1"),
            "name":language.get("name"),
            "englishName":language.get("english_name")
        })
    return transformedLanguages
