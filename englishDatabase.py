import requests
import sqlite3
import urllib.request
from PIL import Image
from datetime import datetime

# this has to run before the main program so that it can actually use data from database. This will be solved later.

connection = sqlite3.connect('databaseEnglish.db')
cursor = connection.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS MovieDetails(movieId int, title VARCHAR(255), runtime int, releaseYear int, vote_average float, original_language VARCHAR(255), overview VARCHAR(255), popularity float, imdbId VARCHAR(255), poster int)")
connection.commit()
cursor.execute("CREATE TABLE IF NOT EXISTS CastDetails(movieId int, castId int, name VARCHAR(255))")
connection.commit()
cursor.execute("CREATE TABLE IF NOT EXISTS DirectorDetails(movieId int, crewId int, name VARCHAR(255))")
connection.commit()
# cursor.execute("CREATE TABLE IF NOT EXISTS WatchProviderUK(movieId int, buy VARCHAR(255), rent VARCHAR(255))")
# connection.commit()
cursor.execute("CREATE TABLE IF NOT EXISTS NowShowing(columnNumber int, movieId int)")
cursor.execute("DROP TABLE IF EXISTS baseGenres")
connection.commit()
cursor.execute("CREATE TABLE IF NOT EXISTS baseGenres(genre VARCHAR(255))")
connection.commit()
cursor.execute("CREATE TABLE IF NOT EXISTS MovieGenre(movieId int, specificGenre VARCHAR(255))")
connection.commit()
# cursor.execute("CREATE TABLE IF NOT EXISTS WatchProviderBuyUK(movieId int, buyService VARCHAR(255))")
# connection.commit()
# cursor.execute("CREATE TABLE IF NOT EXISTS WatchProviderRentUK(movieId int, rentService VARCHAR(255))")
# connection.commit()
cursor.execute("CREATE TABLE IF NOT EXISTS WatchProviderStreamingUK(movieId int, streamingService VARCHAR(255))")
connection.commit()
# interlinked tables


base_url = "https://api.themoviedb.org/3/"

headers = {
    "accept": "application/json",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJhYjQ3MzBhM2FmMDdlZWI0NGJkY2M2ODAyOWNhZTY4NSIsIm5iZiI6MTc4MjA0NDEzMC41MTUsInN1YiI6IjZhMzdkNWUyNDg4MDVhMWM2NGE1YzNkMCIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.ITrgnaK4FJmgMxLRkvxYo9y80_5sqZ2R2JrAMiRim3o"
}

# api calling



def getGenreData():
        url = f"{base_url}/genre/movie/list?language=en-US"
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            allGenreData = response.json()
            return allGenreData
        else:
            print("Failed to get film data")

allGenres = getGenreData()


if allGenres:
    for eachGenre in allGenres["genres"]:
        genreQuery = (f"INSERT INTO baseGenres (genre) VALUES (?)")
        genreData = ([eachGenre["name"]])
        #    print(genreData)
        cursor.execute(genreQuery,genreData)
        connection.commit()

count = 0

def totalPages():
    url = f"{base_url}/discover/movie?include_adult=false&include_video=false&language=en-US&page=1&sort_by=vote_count.desc"
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        pageNumberCall = response.json()
        return pageNumberCall
    else:
        print("Failed to get film data")

pageNumber = totalPages()
totalPageNumber = pageNumber["total_pages"]

# for p in range (1, 552):
for p in range (1, totalPageNumber):


    def getLanguageData(x):
        # url = f"{base_url}/movie/top_rated?language=en-US&page={x}"
        # response = requests.get(url, headers=headers)

        # if response.status_code == 200:
        #     allIdData = response.json()
        #     return allIdData
        # else:
        #     print("Failed to get film data")

        url = f"{base_url}/discover/movie?include_adult=false&include_video=false&language=en-US&page={x}&sort_by=vote_count.desc"
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            allIdData = response.json()
            return allIdData
        else:
            print("Failed to get film data")
    allLanguageData = getLanguageData(p)
    getLanguageData(p)
    

    malCode = []
    popularityNumbers = []

    if allLanguageData:
        for eachEnglishId in allLanguageData["results"]:
            malCode.append(eachEnglishId["id"])
            popularityNumbers.append(eachEnglishId["popularity"])
        malPages = allLanguageData["total_pages"]
        


    # if latestId:
    for x,y in zip(malCode, popularityNumbers):
        cursor.execute("SELECT movieId FROM MovieDetails")
        allIdInTable = cursor.fetchall()
        
        for j in range(2):
            for i in allIdInTable:
                if x in i:
                    # print("duplicate found: ", x)
                    x = x + 1

        # for i in allIdInTable:
        #     if x in i:
        #         print("DOUBLEduplicate found: ", x)
        #         x = x + 1
                                 

        def getFilmData():
            url = f"{base_url}/movie/{x}?language=en-GB"
            # print("checkpoint 2")
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                allFilmData = response.json()
                return allFilmData
            else:
                print("Failed to get film data #2")
        allData = getFilmData()

        def getCastData():
                url = f"{base_url}/movie/{x}/credits"
                # print("checkpoint 3")
                response = requests.get(url, headers=headers)
                if response.status_code == 200:
                    allFilmData = response.json()
                    return allFilmData
                else:
                    print("Failed to get film data #2")
        allCast = getCastData()


        def getCinemaData():
                url = f"{base_url}/movie/now_playing?language=en-US&page=1&region=GB"
                # print("checkpoint 3")
                response = requests.get(url, headers=headers)
                if response.status_code == 200:
                    allFilmData = response.json()
                    return allFilmData
                else:
                    print("Failed to get film data #2")
        allCinema = getCinemaData()

        def getProviderData():
            url = f"{base_url}/movie/{x}/watch/providers"
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                allProviderData = response.json()
                return allProviderData
            else:
                print("Failed to get provider data")
        allProvider = getProviderData()

        def getReleaseDateUK():
                url = f"{base_url}/movie/{x}/release_dates"
                # print("checkpoint 3")
                response = requests.get(url, headers=headers)
                if response.status_code == 200:
                    allFilmData = response.json()
                    return allFilmData
                else:
                    print("Failed to get film data #2")
        allReleaseDateUK = getReleaseDateUK()

        if allData:
            if allData["runtime"] >= 60 and allData["vote_average"] > 0 and allData["original_language"] == "en":
                        print(allData["id"])
                        # baseReleaseYear = 
                        for i in range (len(allReleaseDateUK["results"])):
                            # print(i)
                            if allReleaseDateUK["results"][i]["iso_3166_1"] == "GB":
                                baseReleaseYear = allReleaseDateUK["results"][i]["release_dates"][-1]
                                baseReleaseYear = baseReleaseYear["release_date"]
                                # print(baseReleaseYear)
                                # print(baseReleaseYear[29]["iso_3166_1"])
                                break
                            else:
                                continue
                        else:
                            baseReleaseYear = allData["release_date"]
#
                        #WORK HERE
                        # print(baseReleaseYear)
                        releaseYear = int(baseReleaseYear[0:4])
                        releaseMonth = int(baseReleaseYear[5:7])
                        releaseDay = int(baseReleaseYear[8:10])
                        dateOne = datetime(releaseYear, releaseMonth, releaseDay)
                        maxCurrentDates = allCinema["dates"]["maximum"]
                        #the spacing
                        maxReleaseYear = int(maxCurrentDates[0:4])
                        maxReleaseMonth = int(maxCurrentDates[5:7])
                        maxReleaseDay = int(maxCurrentDates[8:])
                        minCurrentDates = allCinema["dates"]["minimum"]
                        #the spacing
                        minReleaseYear = int(minCurrentDates[0:4])
                        minReleaseMonth = int(minCurrentDates[5:7])
                        minReleaseDay = int(minCurrentDates[8:])
                        # print(minReleaseDay, minReleaseMonth, minReleaseYear)
                        maxDate = datetime(maxReleaseYear, maxReleaseMonth, maxReleaseDay)
                        minDate = datetime(minReleaseYear, minReleaseMonth, minReleaseDay)

                        currentYear = datetime.now()

                        if dateOne >= minDate and dateOne <= maxDate and allData["vote_count"] >= 400 or releaseYear >= 2000 and releaseYear <= currentYear.year and allData["vote_count"] >= 5000:
                            #image stuff
                            posterPath = allData["poster_path"]
                            posterURL = f"https://image.tmdb.org/t/p/w500/{posterPath}"
                            # urllib.request.urlretrieve(posterURL, f"EnglishPosters\{allData["id"]}.png")
                            try:
                                urllib.request.urlretrieve(posterURL, f"EnglishPosters\{allData["id"]}.png")

                                movieQuery = (f"INSERT INTO MovieDetails (movieId, runtime, title, releaseYear, vote_average, original_language, overview, popularity, imdbId, poster) VALUES(?, ?, ?, ?, ? ,? ,?,?, ?,?)")
                                movieData = ([allData["id"], allData["runtime"], allData["title"],releaseYear, allData["vote_average"], allData["original_language"],allData["overview"], y, allData["imdb_id"], f"{allData["id"]}.png" ])
                                cursor.execute(movieQuery,movieData)
                                connection.commit()
            
                                for eachGenre in allData["genres"]:   
                                    movieGenreQuery = (f"INSERT INTO MovieGenre(movieId, specificGenre) VALUES (?,?)")
                                    movieGenreData = (allData["id"], eachGenre["name"])
                                    cursor.execute(movieGenreQuery,movieGenreData)
                                    # print("Done!")
                                    connection.commit()

                                for i in allCinema["results"]:
                                    if allData["id"] == i["id"]:
                                        movieQuery = ("INSERT INTO NowShowing(columnNumber, movieId) VALUES(?, ?)")
                                        movieData = ([count, allData["id"]])
                                        cursor.execute(movieQuery,movieData)  
                                        count = count + 1
                                        connection.commit()
                                                                                                        
                            except urllib.error.HTTPError as err:
                                x = x + 1

                            if allCast:
                                if len(allCast["cast"]) >= 5:
                                    for i in range(0,5):
                                        movieQuery = (f"INSERT INTO CastDetails (movieId, castId, name) VALUES(?, ?, ?)")
                                        movieData = ([allCast["id"], allCast["cast"][i]["id"] , allCast["cast"][i]["name"] ])
                                        cursor.execute(movieQuery,movieData)
                                        connection.commit()
                                else:
                                    for i in range(len(allCast["cast"])):
                                        movieQuery = (f"INSERT INTO CastDetails (movieId, castId, name) VALUES(?, ?, ?)")
                                        movieData = ([allCast["id"], allCast["cast"][i]["id"] , allCast["cast"][i]["name"] ])
                                        cursor.execute(movieQuery,movieData)
                                        connection.commit()
                                # for i in range(len(allCast["cast"])):    
                                    # if not allCast["cast"]:
                                    #     newId = allCast["id"] + 1
                                    #     movieQuery = (f"INSERT INTO CastDetails (movieId, castId, name) VALUES(?, ?, ?)")
                                    #     movieData = ([newId, allCast["cast"][i]["id"] , allCast["cast"][i]["name"] ])
                                    #     cursor.execute(movieQuery,movieData)
                                    #     connection.commit()
                                    # else:
                                    # movieQuery = (f"INSERT INTO CastDetails (movieId, castId, name) VALUES(?, ?, ?)")
                                    # movieData = ([allCast["id"], allCast["cast"][i]["id"] , allCast["cast"][i]["name"] ])
                                    # cursor.execute(movieQuery,movieData)
                                    # connection.commit()
                                # for i in range(len(allCast["crew"])): 
                                #     movieQuery = (f"INSERT INTO CrewDetails (movieId, crewId, name, job) VALUES(?, ?, ?, ?)")
                                #     movieData = ([allCast["id"], allCast["crew"][i]["id"] , allCast["crew"][i]["name"], allCast["crew"][i]["job"] ])
                                #     cursor.execute(movieQuery,movieData)
                                #     connection.commit()
                                for i in range(len(allCast["crew"])):
                                    if allCast["crew"][i]["job"] == "Director":
                                        movieQuery = (f"INSERT INTO DirectorDetails (movieId, crewId, name) VALUES(?, ?, ?)")
                                        movieData = ([allCast["id"], allCast["crew"][i]["id"] , allCast["crew"][i]["name"] ])
                                        cursor.execute(movieQuery,movieData)
                                        connection.commit()
                            
                            if allProvider:
                            #FOREACH THINGINIGNIHNIGBN
                                if "GB" in allProvider["results"]:

                                    # if "buy" in allProvider["results"]["GB"]:
                                    #     buy = allProvider["results"]["GB"]["buy"]
                                    #     for eachBuy in buy:
                                    #         buyName = eachBuy["provider_name"]
                                    #         movieQuery = (f"INSERT INTO WatchProviderBuyUK (movieId, buyService) VALUES(?, ?)")
                                    #         movieData = ([allProvider["id"], buyName])
                                    #         cursor.execute(movieQuery,movieData)
                                    #         connection.commit()
                                    # if "rent" in allProvider["results"]["GB"]:
                                    #     rent = allProvider["results"]["GB"]["rent"]
                                    #     for eachRent in buy:
                                    #         rentName = eachRent["provider_name"]
                                    #         movieQuery = (f"INSERT INTO WatchProviderRentUK (movieId, rentService) VALUES(?, ?)")
                                    #         movieData = ([allProvider["id"], rentName])
                                    #         cursor.execute(movieQuery,movieData)                                            
                                    #         connection.commit()
                                    if "flatrate" in allProvider["results"]["GB"]:
                                        flatrate = allProvider["results"]["GB"]["flatrate"]
                                        for eachStreaming in flatrate:
                                            streamingName = eachStreaming["provider_name"]
                                            movieQuery = (f"INSERT INTO WatchProviderStreamingUK (movieId, streamingService) VALUES(?, ?)")
                                            movieData = ([allProvider["id"], streamingName])
                                            cursor.execute(movieQuery,movieData)                                            
                                            connection.commit()
                                                        
                                    #add placeholder poster
                            # elif releaseYear == 2026:
                    # elif allData["vote_count"] > 400:

            else:
                x = x + 1


            

                                    # movieQuery = (f"INSERT INTO WatchProviderUK (movieId, rent) VALUES(?, ?)")
                                    # movieData = ([allProvider["id"], rentName])
                                    # cursor.execute(movieQuery,movieData)
                                    # connection.commit()
                    
                    # movieQuery = (f"INSERT INTO WatchProviderUK (movieId, buy, rent) VALUES(?, ?, ?)")
                    # movieData = ([allProvider["id"], buyName, rentName])
                    # cursor.execute(movieQuery,movieData)
                    # connection.commit()


            
            





