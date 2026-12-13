import sqlite3
connection = sqlite3.connect('databaseEnglish.db')
cursor = connection.cursor()
connection.commit()

class ConversionAlgorithms:
    def __init__(self, listOne, listTwo):
          self.listOne = listOne
          self.listTwo = listTwo

    def cosineSimilarity(self):
        sum = 0
        for x, y in zip(self.listOne, self.listTwo):
            int(x)
            int(y)
            sum = sum + (x*y)

        xSquared = 0
        for x in self.listOne:
            xSquared = xSquared + ((x)**2)

        ySquared = 0
        for y in self.listTwo:
            ySquared = ySquared + ((y)**2)


        xRoot = xSquared**(1/2)
        yRoot = ySquared**(1/2)

        totalRoot = xRoot * yRoot

        finalSum = 0
        if totalRoot == 0:
            return finalSum
        else:
            finalSum = (sum/totalRoot)
            return finalSum

    def genreEncoding(self):
        genreCode = []
        # cursor.execute("SELECT(genre) AS lowerGenre FROM baseGenres")
        cursor.execute("SELECT LOWER(genre) FROM baseGenres")
        for x in cursor.fetchall():
            if (x[0]) in self.listTwo:
                # print(x)
                genreCode.append(1)
            else:
                genreCode.append(0)
        # print(genreCode)
        return genreCode