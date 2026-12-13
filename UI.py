from customtkinter import *
from PIL import Image
import sqlite3
import time
import requests
import webbrowser
import random

from ConversionAlgorithmsClass import ConversionAlgorithms
from MovieIdClass import MovieId
from UserDetailsClass import UserDetails
from CompareClass import Compare
from FinalResultsClass import FinalResult
from MergeSortClass import MergeSort
from DatabaseDetailsClass import DatabaseDetails

#this can probably be made into a function tbh 10-18
connection = sqlite3.connect('databaseEnglish.db')

cursor = connection.cursor()
cursor.execute("DROP TABLE IF EXISTS compareTable")
cursor.execute("CREATE TABLE IF NOT EXISTS compareTable(movieId int, detailCosine float)")
connection.commit()


app = CTk()
app.title("Movie Recommendation System")
app.attributes("-fullscreen", True)
app.configure(fg_color="#3D5265")
app.geometry("1920x1080")

tabview = CTkTabview(master=app, fg_color="#3D5265", width=1880, height=1000, segmented_button_fg_color="#3D5265", segmented_button_selected_color="#1c3041")
tabview.grid(pady=20, padx=20)
tabview.grid_propagate(False)
tabOne = tabview.add("Home")
tabTwo = tabview.add("Details")

def exit():
    app.destroy()


exitButton = CTkButton(app, text="exit", command=exit, fg_color="#411c1c", text_color="white", font=("Poppins", 13))
exitButton.place(x=1737, y=25)

detailBox = CTkFrame(tabOne, width=300, height=500, fg_color="#1c3041")
genreBox = CTkFrame(tabOne, width=500, height=500, fg_color="#1c3041")
buttonBox = CTkFrame(tabOne, width=214, height=500, fg_color="#1c3041")
titleBox = CTkFrame(tabOne, width=780, height=500, fg_color="#1c3041")
resultBox = CTkFrame(tabOne, width=1847, height=400, fg_color="#1c3041")
detailBox.grid_propagate(False)
genreBox.grid_propagate(False)
buttonBox.grid_propagate(False)
titleBox.grid_propagate(False)
resultBox.grid_propagate(False)


detailBox.place(x=806, y=10)
genreBox.place(x=1123, y=10)
buttonBox.place(x=1640, y=10)
titleBox.place(x=10, y=10)
resultBox.place(x=10, y=537)

def randomMovie():

    entryList[0].delete(0, END)
    entryList[1].delete(0, END)
    entryList[2].delete(0, END)

    for i in checkGenreList:
        i.deselect()

    userDuration = random.randrange(1,241)
    userRating = random.randrange(1,11)
    userYear = random.randrange(2000,2027)
    #add current year
    entryList[0].insert(0, userDuration)
    entryList[1].insert(0, userRating)
    entryList[2].insert(0, userYear)

    userGenre = []

    randomGenreList = random.sample(range(0,18), random.randrange(1,4))
    for i in randomGenreList:
        print(i)
        checkGenreList[i].select()

    for i in checkTwoGenreList:
        if i.get() == "on":
            userGenre.append(1)
        else:
            userGenre.append(0)        

    userinput(userDuration, userRating, userYear, userGenre)
    randomButton.configure(state="disabled")
    btn.configure(state="disabled")

def information():

    userGenre = []

    # for i in checkGenre:
    if all(i == 0 for i in checkTwoGenreList) and not entryList:
        againPopUp = CTkInputDialog(text="Give at least one input")
    else:
        if not entryList[0].get():
            userDuration = random.randrange(1,241)
        else:
            userDuration = float(entryList[0].get())
    
        if not entryList[1].get():
            userRating = random.randrange(1,11)
        else:
            userRating = float(entryList[1].get())
    
        if not entryList[2].get():
            userYear = random.randrange(2000,2027)
        else:
            userYear = float(entryList[2].get())  

        if all(i == 0 for i in checkTwoGenreList):
            randomGenreList = random.sample(range(0,18), random.randrange(1,4))
            for i in randomGenreList:
                checkGenreList[i].select()

            for k in checkTwoGenreList:
                if k.get() == "on":
                    userGenre.append(1)
                else:
                    userGenre.append(0) 
        else:
            for k in checkTwoGenreList:
                if k.get() == "on":
                    userGenre.append(1)
                else:
                    userGenre.append(0)
    
    userinput(userDuration, userRating, userYear, userGenre)
    btn.configure(state="disabled")
    randomButton.configure(state="disabled")

def reset():
    cursor = connection.cursor()
    cursor.execute("DELETE FROM compareTable")
    cursor.execute("CREATE TABLE IF NOT EXISTS compareTable(movieId int, detailCosine float, genreCosine float)")
    connection.commit()
    
    if resultBox:
        for button in resultBox.winfo_children():
            button.destroy()

    btn.configure(state="normal")
    randomButton.configure(state="normal")

FontManager.load_font("Poppins-Regular.ttf")
FontManager.load_font("Notable-Regular.ttf")

recommendLabel = CTkLabel(master=titleBox, text="Which Movie?", text_color="white", font=("Notable", 68))
countFilmsLabel = CTkLabel(master=titleBox, text=f"Number Of Films In The Database: {DatabaseDetails.countFilms()[0]}", text_color="white", font=("Poppins", 23))
highestRatingLabel = CTkLabel(master=titleBox, text=f"Highest Rating in Database: {DatabaseDetails.highestRated()[0]}", text_color="white", font=("Poppins", 23))
lowestRatingLabel = CTkLabel(master=titleBox, text=f"Lowest Rating in Database: {DatabaseDetails.lowestRated()[0]}", text_color="white", font=("Poppins", 23))

recommendLabel.place(x=65, y=65)
countFilmsLabel.place(x=65, y=220)
highestRatingLabel.place(x=65, y=270)
lowestRatingLabel.place(x=65, y=320)

detailNameSet = ["Duration", "Rating", "Release Year"]
detailRangeSet = ["1 - 240", "1 - 10", "2000 - 2026"]
entryList = []

genreNamesSetOne = ["Action","Adventure","Animation","Comedy","Crime","Documentary","Drama"]
genreNamesSetTwo = ["Family","Fantasy","History","Horror","Music","Mystery","Romance"]
genreNamesSetThree = ["Science Fiction","TV Movie","Thriller","War"]
genreNameSets = [genreNamesSetOne, genreNamesSetTwo, genreNamesSetThree]

checkGenreList = []
checkTwoGenreList = []
genreYDistance = [441,441, 301]

for x, y, z in zip(detailNameSet, detailRangeSet, range(70,311, 120)):
    label = CTkLabel(master=detailBox, text=x, fg_color="#3D5265", corner_radius=5, width=150, font=("Poppins", 15))
    entry = CTkEntry(master=detailBox, placeholder_text=y, fg_color="white", width=150, text_color="#3D5265", font=("Poppins", 15)) 
    label.place(x=70, y=z)
    entry.place(x=70, y=z+50)
    entryList.append(entry)

for i,j, k in zip(range(50, 311, 120), genreYDistance, genreNameSets):
    for x,y  in zip(k, range(20, j, 70)) :
        checkGenre = StringVar(value="off")
        genreCheckbox = CTkCheckBox(master=genreBox, text=x, variable=checkGenre, onvalue="on", offvalue="off", font=("Poppins", 12))
        genreCheckbox.place(x=i, y=y)
        checkGenreList.append(genreCheckbox)
        checkTwoGenreList.append(checkGenre)


btn = CTkButton(master=buttonBox, text="submit", fg_color="#3D5265",text_color="white" , command=information, font=("Poppins", 15))
clearButton = CTkButton(master=buttonBox, text="clear", fg_color="#3D5265",text_color="white" , command=reset, font=("Poppins", 15))
randomButton = CTkButton(master=buttonBox, text="random", fg_color="#3D5265",text_color="white" , command=randomMovie, font=("Poppins", 15))

btn.place(x=40, y=200)
clearButton.place(x=40,y=300)
randomButton.place(x=40,y=150)


def userinput(duration,rating, year, genres):
    newUserDuration = duration
    newUserRating = rating
    newUserYear = year

    if newUserDuration > 240 or newUserDuration < 0:
        againPopUp = CTkInputDialog(text="Try Again")
    elif newUserRating > 10 or newUserRating < 0:
        againPopUp = CTkInputDialog(text="Try Again")
    elif newUserYear > 2026 or newUserYear < 2000:
        againPopUp = CTkInputDialog(text="Try Again")
    else:
        normalisedUser = UserDetails(newUserDuration, newUserRating, newUserYear)
        normalisedUserDuration = normalisedUser.normalisationDuration()
        normalisedUserRating = normalisedUser.normalisationVote()
        normalisedUserYear = normalisedUser.normalisationYear()
        userMovieDetails = []
        userMovieDetails.append(normalisedUserDuration)
        userMovieDetails.append(normalisedUserRating)
        userMovieDetails.append(normalisedUserYear)

        newUserGenres = genres
        finalCoordinate = userMovieDetails
        for i in newUserGenres:
            finalCoordinate.append(i)

        frameResult = CTkFrame(tabTwo, width=1825, height=950, fg_color="#1c3041")
        frameResult.grid_propagate(False)
        frameResult.grid(column = 0, row=0,pady=10, padx=20)

        frameResultOverview = CTkScrollableFrame(tabTwo, width=930, height=290, fg_color="#1c3041")
        frameResultOverview.place(x= 520, y=170)

    def details(movieId, title, rating, overview, runtime, language, year,imdb, cast, crew, genre,  stream):

        def openLink():
            webbrowser.open(f"https://www.imdb.com/title/{imdb}")

        def returnHome():
            backTab.destroy()
            tabview.set("Home")

        if frameResult:
            for label in frameResult.winfo_children():
                label.destroy()

        if frameResultOverview:
            for label in frameResultOverview.winfo_children():
                label.destroy()


        tabview.set("Details")
        moviePoster = MovieId(movieId)
        FontManager.load_font("RozhaOne-Regular.ttf")
        FontManager.load_font("Poppins-Regular.ttf")
        FontManager.load_font("Poppins-ExtraLight.ttf")
        FontManager.load_font("Poppins-Medium.ttf")
        moviePoster = moviePoster.getImage()
        resultImage = CTkImage(light_image=Image.open(f"EnglishPosters\{moviePoster[0]}"), dark_image=Image.open(f"EnglishPosters\{moviePoster[0]}"), size=(400,600))
        imageLabel = CTkButton(frameResult,text="", image=resultImage, command=openLink, fg_color="transparent", hover_color="#8d969e", border_spacing=5, border_width=1, corner_radius=2, border_color="#43525f")
        titleLabel = CTkLabel(frameResult, text=f"{title}", font=("Rozha One", 50))
        yearLabel = CTkLabel(frameResult, text=f"{year}", font=("Poppins ExtraLight", 25))
        clickLabel = CTkLabel(frameResult, text="Click the poster for more details", font=("Poppins ExtraLight", 25))
        overviewLabel = CTkLabel(frameResultOverview, text=f"{overview}", font=("Poppins", 25), justify="left", wraplength=890, corner_radius=0)
        ratingTitleLabel = CTkLabel(frameResult, text=f"Rating:", font=("Poppins Medium", 25))
        ratingLabel = CTkLabel(frameResult, text=f"{rating}", font=("Poppins ExtraLight", 25))
        runtimeTitleLabel = CTkLabel(frameResult, text=f"Duration:", font=("Poppins Medium", 25))
        runtimeLabel = CTkLabel(frameResult, text=f"{runtime}", font=("Poppins ExtraLight", 25))
        languageTitleLabel = CTkLabel(frameResult, text=f"Language:", font=("Poppins Medium", 25))
        languageLabel = CTkLabel(frameResult, text=f"{language}", font=("Poppins ExtraLight", 25))
        backTab = CTkButton(app, text="Back", command=returnHome, fg_color="#1c3041",text_color="white", font=("Poppins", 15))

        cinemaLabel = CTkLabel(frameResult, text="Currently In \nThe Cinema?", font=("Poppins Medium", 25), justify=LEFT)
        cinemaBool = MovieId(movieId)
        cinemaBool = cinemaBool.userNowShowing()
        if cinemaBool == True:
            cinemaTitleLabel = CTkLabel(frameResult, text="Yes", font=("Poppins ExtraLight", 25))
        else:
            cinemaTitleLabel = CTkLabel(frameResult, text="No", font=("Poppins ExtraLight", 25))
        


        genreLabel = CTkLabel(frameResult, text=f"Genres: ", font=("Poppins Medium", 25))
        genreCount = 0
        for i in genre:
            genreTestLabel = CTkLabel(frameResult, text=f"{i}", font=("Poppins ExtraLight", 25))
            genreTestLabel.place(x=740, y= 540 + genreCount)
            genreCount = genreCount + 40


        castLabel = CTkLabel(frameResult, text=f"Cast: ", font=("Poppins Medium", 25))
        castCount = 0
        for i in cast:
            memberLabel = CTkLabel(frameResult, text=f"{i}", font=("Poppins ExtraLight", 25))
            memberLabel.place(x=1500, y = 550 + castCount)
            castCount = castCount + 40

        crewLabel = CTkLabel(frameResult, text=f"Director: ", font=("Poppins Medium", 25))
        crewCount = 0
        # print(crew)
        for i in crew:
            crewMemberLabel = CTkLabel(frameResult, text=f"{i}", font=("Poppins ExtraLight", 25))
            crewMemberLabel.place(x=1500, y = 170 + crewCount)
            crewCount = crewCount + 40

        streamLabel = CTkLabel(frameResult, text=f"Stream On: ", font=("Poppins Medium", 25))
        streamCount = 0
        for i in stream:
            eachStreamLabel = CTkLabel(frameResult, text=f"{i}", font=("Poppins ExtraLight", 25))
            eachStreamLabel.place(x=960, y= 540 + streamCount)
            streamCount = streamCount + 40


        imageLabel.place(x=50, y=50)
        clickLabel.place(x=60, y= 700)
        overviewLabel.grid(column = 0, row=0,pady=10, padx=10)
        titleLabel.place(x=510,y=50)
        yearLabel.place(x=510, y=110)
        ratingTitleLabel.place(x=510, y=500)
        ratingLabel.place(x=510, y=540)
        runtimeTitleLabel.place(x=510, y=580)
        runtimeLabel.place(x=510, y=620)
        languageTitleLabel.place(x=510, y=660)
        languageLabel.place(x=510, y=700)
        backTab.place(x=50, y=25 )
        cinemaLabel.place(x=510, y=740)
        cinemaTitleLabel.place(x=510, y=820)


        # rentLabel.place(x=1230, y=500)
        streamLabel.place(x=960, y=500)
        # buyLabel.place(x=980, y=500)
        genreLabel.place(x=740, y=500)


        castLabel.place(x=1500, y=500)
        crewLabel.place(x=1500, y=130)


    results = Compare(finalCoordinate, None)
    results.compareEachFilm()
    allMovieRecommendation =[]
    allMovieRecommendation = FinalResult.resultLists()


    resultLabels = []

    for i,j in zip(allMovieRecommendation, range(1,6)):
        moviePoster = MovieId(i[0])
        moviePoster = moviePoster.getImage()
        #dont need both light and dark
        finalImage = CTkImage(light_image=Image.open(f"EnglishPosters\{moviePoster[0]}"), dark_image=Image.open(f"EnglishPosters\{moviePoster[0]}"), size=(200,300))
        finalLabel = CTkButton(master=resultBox,text="", image=finalImage, border_spacing=10, fg_color="#3D5265", command=lambda i=i: details(i[0], i[1], i[2], i[3], i[4], i[5], i[7], i[8], i[9], i[10], i[11], i[12]))    
        resultLabels.append(finalLabel)
        finalLabel.place(x= j*240, y=50)



    exportBox= CTkFrame(master=resultBox, width=200, height=250, fg_color="#3D5265")
    exportBox.place(x=1550, y =85)

    #make sure it doesnt delete previous files
    def movieDetails():
        userFileName = fileName.get()

        if userFileName == "":
            userFileName = random.randrange(1,10000000000000000)


        movie = open(f"{userFileName}.txt", "w")
        for i in allMovieRecommendation:
            for j in i:
                movie.write(f"{str(j)} \n")
            else:
                movie.write("Details Cannot Be Inserted.")
            movie.write(f"\n")
        movie.close()
        if exportBox:
            for label in exportBox.winfo_children():
                label.destroy()

        fileConfirm = CTkLabel(master=exportBox, text=f"results have been\nsaved as\n{userFileName}.txt", font=("Poppins", 15))
        fileConfirm.place(x=25, y=75)

    exportLabel = CTkLabel(master=exportBox, text="export the results \nas a text file called...", font=("Poppins", 15))
    exportLabel.place(x=25, y=40)
    fileName = CTkEntry(master=exportBox, placeholder_text="enter file name here", fg_color="white", width=150, text_color="#3D5265", font=("Poppins", 12) )
    fileName.place(x=25, y=110)
    exportButton = CTkButton(master=exportBox, text="export results", command=movieDetails, fg_color="#1c3041",text_color="white", font=("Poppins", 15))
    exportButton.place(x=30, y=155)



    def sorting(choice):
        options = ["Lowest Rated (to) Highest Rated", "Lowest Duration (to) Highest Duration", "Least Popular (to) Most Popular"]
        # resultLabels = [finalLabel, finalLabelTwo, finalLabelThree, finalLabelFour, finalLabelFive]
        #maybe have a loop here
        ratingList = [allMovieRecommendation[0][2], allMovieRecommendation[1][2], allMovieRecommendation[2][2], allMovieRecommendation[3][2], allMovieRecommendation[4][2]]
        durationList = [allMovieRecommendation[0][4], allMovieRecommendation[1][4], allMovieRecommendation[2][4], allMovieRecommendation[3][4], allMovieRecommendation[4][4]]
        popularityList = [allMovieRecommendation[0][6], allMovieRecommendation[1][6], allMovieRecommendation[2][6], allMovieRecommendation[3][6], allMovieRecommendation[4][6]]

        optionList = [ratingList, durationList, popularityList]

        for n,m,z in zip(options, optionList, range(2,7,2)):
            if choice == "Most Similar (to) Least Similar":
                for x,y in zip(resultLabels, range(1,6)):
                    x.place(x=y*240, y=50)

            if choice == n:
                print(m)
                sortList = MergeSort.sort(m)
                print(sortList)

        
                # for l in range(2,7,2):
                for j in range(0,5):    
                        if sortList[j] == allMovieRecommendation[0][z]:
                            numberOne = j + 1
                        if sortList[j] == allMovieRecommendation[1][z]:
                            numberTwo = j + 1
                        if sortList[j] == allMovieRecommendation[2][z]:
                            numberThree = j + 1
                        if sortList[j] == allMovieRecommendation[3][z]:
                            numberFour = j + 1
                        if sortList[j] == allMovieRecommendation[4][z]:
                            numberFive = j + 1

                numbers = [numberOne, numberTwo, numberThree,numberFour, numberFive]
                print("numbers #1: ", numbers)  

                for i in numbers:
                    #queue stuff
                    totalNumber = numbers.count(i)
                    if totalNumber > 1:
                        k = numbers.index(i)
                        print(k)
                        numbers.pop(k)
                        m = i - 1
                        print(m)
                        numbers.insert(k, m)
                print("numbers #2: ", numbers)       

                for x,y in zip(resultLabels, range(0,5)):
                    x.place(x=numbers[y]*240, y=50)
            else:
                continue

            
    filterDropdown = CTkComboBox(master=resultBox, values=["Most Similar (to) Least Similar","Lowest Rated (to) Highest Rated", "Lowest Duration (to) Highest Duration", "Least Popular (to) Most Popular"], width=350, fg_color="#3D5265", border_color="#3D5265", button_color="#3D5265", command=sorting, font=("Poppins", 15))
    filterDropdown.place(x = 1470, y=10)
    # resultLabel = CTkLabel(master=resultBox, text=f"Result:\nTitle: {title} \nRating: {vote_average} \nOverview: {overview} \nRuntime: {runtime} \nLanguage: {original_language}")
    # resultLabel.grid(padx=10, pady=30)
app.mainloop()



#CHECKLIST
# Merge sort
# If films have same duration/rating etc, they overlap and dont show.
#messagebox telling them to enter within range (duration/rating)
#when they press onyl submit wiht no other details, gives random films????
# if the film is not showing in cinemas anymore, remove it.
#make class diagram in documented design
#fix the compareTable thing pls
#fix genre table
#if genre column is empty
#what if cast was below 5
#select distinct
# get rid of buy and rent table
#if api not working, skip through nowshowing update