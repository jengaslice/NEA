class UserDetails:
    def __init__(self, duration, rating, year):
        self.__duration = duration #private
        self.__rating = rating #private
        self.__year = year

    def normalisationDuration(self):
        normalised = ((self.__duration)/(240))
        return normalised

    def normalisationVote(self):
        if self.__rating == 0:
            normalised = self.__rating
        else:
            normalised = ((self.__rating)/(10))
        return normalised

    def normalisationYear(self):
        #use current year
        normalised = ((self.__year)/(2026))
        return normalised
    
    # def details(self):
    #     print(self.__duration, self.__rating)
    #     #dont really need this

#change MovieDetails into UserDetails