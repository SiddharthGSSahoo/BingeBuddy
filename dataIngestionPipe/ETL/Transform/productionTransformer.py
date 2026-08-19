"""
Transforms Raw Production Companies and Countries Data
Flow:
processETL.py -> transformProductionCompanies()
processETL.py -> transformProductionCountries()
"""
#####################################################################
#####################################################################
#####################################################################

def transformProductionCompanies(rawCompanyData):
    transformedCompanies=[]
    for company in rawCompanyData:
        transformedCompanies.append({
            "companyId":company.get("id"),
            "name":company.get("name"),
            "logoPath":company.get("logo_path"),
            "originCountry":company.get("origin_country")
        })
    return transformedCompanies

def transformProductionCountries(rawCountryData):
    transformedCountries=[]
    for country in rawCountryData:
        transformedCountries.append({
            "countryCode":country.get("iso_3166_1"),
            "name":country.get("name")
        })
    return transformedCountries
