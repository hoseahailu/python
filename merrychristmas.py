
def question():
    answer = int(input("What day is christmas?"))
    if answer == 25:
        print("Correct Merry Christmas (: We wish you a Merry Christmas, \n We wish you a Merry Christmas, \n We wish you a Merry Christmas and a Happy New Year. \n Good tidings we bring\n To you and your kin,\n Good tidings for Christmas and a Happy New Year.")
    else:
        print("Try again")
        question()

question()