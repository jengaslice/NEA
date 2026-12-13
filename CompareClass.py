import sqlite3

connection = sqlite3.connect('databaseEnglish.db')
cursor = connection.cursor()
connection.commit()

from ConversionAlgorithmsClass import ConversionAlgorithms
from MovieIdClass import MovieId
from UserDetailsClass import UserDetails

class Compare(ConversionAlgorithms, MovieId): #inheritance :)
    def __init__(self, listOne, id):
        super().__init__(listOne, id)
        self.listOne = listOne
        self.id = id

    def compareFilm(self):
        # print(y)
        cursor.execute(f"SELECT runtime, vote_average, releaseYear FROM MovieDetails WHERE movieId == {self.id}")
        general = cursor.fetchone()
        # generalRuntime = MovieDetails.normalisationDuration(general[0])
        generalDetails = UserDetails(general[0], general[1], general[2])
        generalRuntime = generalDetails.normalisationDuration()
        # generalVote = MovieDetails.normalisationVote(general[1])
        generalVote = generalDetails.normalisationVote()
        generalYear = generalDetails.normalisationYear()
        cursor.execute(f"SELECT LOWER(specificGenre) FROM MovieGenre WHERE movieId == {self.id}")
        generalGenres = cursor.fetchall()
        generalGenreList = []
        for eachGenre in generalGenres:
            generalGenreList.append(eachGenre[0])
        # codedGeneralGenre = Cosine.genreEncoding(generalGenreList)
        codedGeneralGenre = ConversionAlgorithms(None, generalGenreList)
        codedGeneralGenre = codedGeneralGenre.genreEncoding()
        generalList = [generalRuntime, generalVote, generalYear]
        for i in codedGeneralGenre:
            generalList.append(i)

        cosine = []
        # finalNumber = Cosine.cosineSimilarity(self.listOne, generalList)
        finalNumber = ConversionAlgorithms(self.listOne, generalList)
        finalNumber = finalNumber.cosineSimilarity()
        if finalNumber >= 0.9999995550956565:
            # abs(1-your number) < 1e-5/6/4
            if finalNumber <= 1.0000000000000002:
                finalNumber = 1
        cosine.append(finalNumber)
        # print(f"FINAL COSINE {finalNumber}")
        compareQuery = (f"INSERT INTO compareTable(movieId, detailCosine) VALUES(?,?)")
        compareData = ([self.id, cosine[0]])
        cursor.execute(compareQuery, compareData)
        connection.commit()

    def compareEachFilm(self):
        cursor.execute("SELECT movieId FROM MovieDetails")
        allId = cursor.fetchall()
        # t0 = time.time()
        for eachId in allId:
            #gotta change this
            eachFilm = Compare(self.listOne, eachId[0])
            eachFilm.compareFilm()
            # Compare.compareFilm(eachId[0], x)