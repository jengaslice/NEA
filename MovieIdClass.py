import sqlite3
import requests

connection = sqlite3.connect('databaseEnglish.db')
cursor = connection.cursor()
connection.commit()

base_url = "https://api.themoviedb.org/3/"

headers = {
    "accept": "application/json",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJhYjQ3MzBhM2FmMDdlZWI0NGJkY2M2ODAyOWNhZTY4NSIsIm5iZiI6MTc4MjA0NDEzMC41MTUsInN1YiI6IjZhMzdkNWUyNDg4MDVhMWM2NGE1YzNkMCIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.ITrgnaK4FJmgMxLRkvxYo9y80_5sqZ2R2JrAMiRim3o"
}

class MovieId:
    def __init__(self, id):
        self.id = id

    def getImage(self):
        cursor.execute(f"SELECT poster FROM MovieDetails WHERE movieId == {self.id}")
        moviePosterName = cursor.fetchone()
        return moviePosterName
     
    def userNowShowing(self):
        cursor.execute("SELECT movieId FROM NowShowing")
        checkNowShowing = cursor.fetchall()
        showingNowList = []
        for i in checkNowShowing:
            showingNowList.append(i[0])
        if self.id in showingNowList:
            return True
        else:
            # return False
            #get actual page LIVE not just number, share it with other functions
            url = f"{base_url}/movie/now_playing?language=en-US&page=1&region=GB"
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                allFilmData = response.json()
            else:
                print("Failed")

            for x in range(allFilmData["total_pages"]):
                url = f"{base_url}/movie/now_playing?language=en-US&page={x}&region=GB"
                # print("checkpoint 3")
                response = requests.get(url, headers=headers)
                if response.status_code == 200:
                    allFilmData = response.json()
                else:
                    print("Failed to get film data #2")

                newShowingIds = []

                for j in range(allFilmData["total_results"]):
                    # print(j)
                    for i in allFilmData["results"]:
                        newShowingIds.append(i["id"])

                if self.id in newShowingIds:
                    query = ("INSERT INTO NowShowing(movieId) VALUES(?)")
                    data = ([self.id])
                    cursor.execute(query,data)
                    connection.commit()
                    return True
                elif self.id not in newShowingIds:
                    cursor.execute(f"DELETE FROM NowShowing WHERE movieId == {self.id}")
                    connection.commit()
                    return False
                else:
                    return False