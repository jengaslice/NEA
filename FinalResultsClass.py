import sqlite3

connection = sqlite3.connect('databaseEnglish.db')
cursor = connection.cursor()
connection.commit()

class FinalResult:
    def cosineCompare():
        cursor.execute("SELECT detailCosine AS score FROM compareTable ORDER BY score DESC LIMIT 5")
        result = cursor.fetchmany(size=5)
        print(result)
        finalIdList = []
        for i in range(5):
            # cursor.execute(f"SELECT movieId FROM compareTable WHERE detailCosine == {result[i][1]} AND genreCosine == {result[i][2]}")
            cursor.execute(f"SELECT movieId FROM compareTable WHERE detailCosine == {result[i][0]}")
            finalId = cursor.fetchone()
            finalIdList.append(finalId)

        return finalIdList

    def mainDetailResult(list):
        resultGroupList = []
        for i in list:
            cursor.execute(f"SELECT movieId, title, vote_average, overview, runtime, original_language, popularity, releaseYear, imdbId FROM MovieDetails WHERE movieId == '{i[0]}'")  
            eachResult = cursor.fetchall()
            resultGroupList.append(eachResult)

        return resultGroupList

    def castResult(list):
        castResultList = []
        for i in list:
            cursor.execute(f"SELECT name FROM CastDetails WHERE movieId = '{i[0]}'")
            eachCastMember = cursor.fetchmany(size = 5)
            castResultList.append(eachCastMember)
        return castResultList

    def crewResult(list):
        crewResultList = []
        for i in list:
            cursor.execute(f"SELECT name FROM DirectorDetails WHERE movieId = '{i[0]}'")
            eachCrewMember = cursor.fetchall()
            crewResultList.append(eachCrewMember)
        return crewResultList

    def genreResult(list):
        genreResultList = []
        for i in list:
            cursor.execute(f"SELECT specificGenre FROM MovieGenre WHERE movieId = '{i[0]}'")
            eachGenre = cursor.fetchall()
            genreResultList.append(eachGenre)
        return genreResultList

    def streamingResult(list):
        streamingResultList = []
        for i in list:
            cursor.execute(f"SELECT streamingService FROM WatchProviderStreamingUK WHERE movieId = '{i[0]}'")
            eachStream = cursor.fetchall()
            streamingResultList.append(eachStream)
        # print(streamingResultList)
        return streamingResultList
            
    def resultLists():
        finalIdList = []
        finalIdList = FinalResult.cosineCompare()


        eachMovie = []
        for i in range(5):
            eachMovie.append(FinalResult.mainDetailResult(finalIdList)[i])

        eachMovieList = [[],[],[],[],[]]

        for m,n in zip(eachMovie, eachMovieList):
                for i in m:
                    for j in range(9):
                        n.append(i[j])

        allCast = []
        for i in range(5):
            allCast.append(FinalResult.castResult(finalIdList)[i])

        allCastList = [[],[],[],[],[]]

        for m,n in zip(allCast, allCastList):
            for i in m:
                n.append(i[0])

        for m,n in zip(eachMovieList, allCastList):
            m.append(n)



        allCrew = []
        for i in range(5):
            allCrew.append(FinalResult.crewResult(finalIdList)[i])

        allCrewList = [[],[],[],[],[]]

        for m,n in zip(allCrew, allCrewList):
            for i in m:
                n.append(i[0])

        for m,n in zip(eachMovieList, allCrewList):
            m.append(n)


        resultGenre = []
        for i in range(5):
            resultGenre.append(FinalResult.genreResult(finalIdList)[i])

        resultGenreList = [[],[],[],[],[]]

        for m,n in zip(resultGenre, resultGenreList):
            for i in m:
                n.append(i[0])


        for m,n in zip(eachMovieList, resultGenreList):
            m.append(n)



        allStream = []
        for i in range(5):
            allStream.append(FinalResult.streamingResult(finalIdList)[i])

        allStreamList = [[],[],[],[],[]]

        for m,n in zip(allStream, allStreamList):
            if m == []:
                m.append(["Currently Not Streaming"])
            for i in m:
                n.append(i[0])

        for m,n in zip(eachMovieList, allStreamList):
            m.append(n)

        return eachMovieList[0], eachMovieList[1], eachMovieList[2], eachMovieList[3], eachMovieList[4]