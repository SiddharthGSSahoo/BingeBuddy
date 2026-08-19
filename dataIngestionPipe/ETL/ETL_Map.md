# 🎬 ETL Pipeline Map

A structured breakdown of folders, files, and functions to **separate responsibilities** across **Extract ➔ Transform ➔ Load**.

---

## 📁 ETL/

### 📂 Extract/  
*Only responsible for API Calls & DB Queries*

#### 📄 movieDiscovery.py
- `getMoviesByYear(year, page)` → Fetches a page of movies via TMDB API  
- `discoverMovies(startYear, endYear)` → Paginates TMDB to fetch raw movie lists  

#### 📄 movieDetails.py
- `getMovieIds()` → Queries PostgreSQL for movies missing deep details  
- `getMovieDetails(movieId)` → Fetches credits, genres, etc. via TMDB API  

---

### 📂 Transform/  
*Only responsible for cleaning raw JSON into standardized Python Dictionaries*

#### 📄 movieTransformer.py
- `transformMovieDiscovery(rawMovieData)` → Cleans discovery data (nulls, dates)  
- `transformMovieDetails(rawMovieData)` → Extracts runtime, budget, revenue, IMDb ID  

#### 📄 genreTransformer.py
- `transformGenres(rawGenreData)` → Formats genre list  

#### 📄 creditTransformer.py
- `transformCast(rawCastData)` → Cleans cast details, order, character names  
- `transformCrew(rawCrewData)` → Cleans crew details, jobs, departments  

#### 📄 productionTransformer.py
- `transformProductionCompanies(rawCompanyData)` → Cleans company names, logos, origins  
- `transformProductionCountries(rawCountryData)` → Formats ISO country codes & names  

#### 📄 languageTransformer.py
- `transformSpokenLanguages(rawLanguageData)` → Formats ISO language codes & names  

---

### 📂 Load/  
*Only responsible for SQLAlchemy Sessions, Inserts, and Updates*

#### 📄 movieLoader.py
- `loadDiscoveredMovies(transformedMoviesList)` → Inserts/updates basic movie fields  
- `loadMovieDetails(movieId, transformedDetails)` → Updates runtime, budget, revenue  

#### 📄 genreLoader.py
- `loadGenres(movieId, transformedGenres)` → Upserts Genre + links MovieGenre  

#### 📄 creditLoader.py
- `loadCast(movieId, transformedCast)` → Upserts Person + links MovieCast  
- `loadCrew(movieId, transformedCrew)` → Upserts Person + links MovieCrew  

#### 📄 productionLoader.py
- `loadProductionCompanies(movieId, transformedCompanies)` → Upserts companies + linking  
- `loadProductionCountries(movieId, transformedCountries)` → Upserts countries + linking  

#### 📄 languageLoader.py
- `loadSpokenLanguages(movieId, transformedLanguages)` → Upserts languages + linking  

---

### 📂 Root of ETL  

#### 📄 processETL.py *(The Orchestrator)*
- `runDiscoveryPipeline(startYear, endYear)` → Coordinates Extract ➔ Transform ➔ Load for discovery  
- `runDetailsPipeline(batchSize)` → Coordinates Extract ➔ Transform ➔ Load for deep details  




                 ┌───────────────┐
                 │    SCHEDULER  │
                 └───────┬───────┘
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
       Movie Discovery        Existing Movies
              │                     │
              ▼                     ▼
       New Movie IDs          Refresh Data
              │                     │
              └──────────┬──────────┘
                         ▼
                  Movie Details
                         │
                         ▼
                    Transform
                         │
                         ▼
                     PostgreSQL
                         │
                         ▼
                Change Detection
                         │
                         ▼
                Recommendation
                     Pipeline

            