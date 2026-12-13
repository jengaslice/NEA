import sqlite3

connection = sqlite3.connect('databaseEnglish.db')
cursor = connection.cursor()
connection.commit()

class DatabaseDetails:
    def countFilms():
        cursor.execute("SELECT COUNT(*) FROM MovieDetails")
        numberOfFilms = cursor.fetchone()
        return numberOfFilms

    def highestRated():
        cursor.execute("SELECT MAX(vote_average) FROM MovieDetails")
        highestRating = cursor.fetchone()
        return highestRating

    def lowestRated():
        cursor.execute("SELECT MIN(vote_average) FROM MovieDetails")
        lowestRating = cursor.fetchone()
        return lowestRating