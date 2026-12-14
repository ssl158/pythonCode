lis = [56, 87, 90, 45, 79]


def score1(x):
    def score2():
        print([i for i in x if i >= 60])

    return score2


score1(lis)()
