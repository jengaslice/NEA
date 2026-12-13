class MergeSort:
    # def __init__(self, sortList):
    #     self.sortList = sortList

    def sort(sortList):
        if len(sortList) <= 1:
            return sortList

        numberitems = len(sortList)
        numberitemTwo = numberitems//2
        splitListOne = sortList[:numberitemTwo]
        splitListTwo = sortList[numberitemTwo:]
        finalList = MergeSort.sort(splitListOne)
        finalListTwo = MergeSort.sort(splitListTwo)

        return MergeSort.merge(finalList, finalListTwo)

    def merge(listOne, listTwo):
        finalList = []
        l = 0
        r = 0

        while l < len(listOne) and r < len(listTwo):
            if listOne[l] < listTwo[r]:
                finalList.append(listOne[l])
                l = l + 1
            else:
                finalList.append(listTwo[r])
                r = r+1

        finalList.extend(listOne[l:])

        for i in listTwo[r:]:
            finalList.append(i)

        # finalList.extend(listTwo[r:])

        return finalList

