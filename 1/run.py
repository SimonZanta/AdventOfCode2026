f = open('input.txt', 'r')

content = f.read().split()

f.close()

listOfVals = {}

for i in content:
    if(listOfVals.get(i)):
        listOfVals[i] = listOfVals[i] + 1
    else:
        listOfVals[i] = 1

sortedHighes = sorted(listOfVals.items(), key=lambda x: x[1], reverse=True)

calculatedHighes = int(sortedHighes[0][0]) * int(sortedHighes[1][0]) * int(sortedHighes[2][0])
calculatedLowest = int(sortedHighes[-1][0]) * int(sortedHighes[-2][0]) * int(sortedHighes[-3][0])

print(sortedHighes[-1][0], sortedHighes[-2][0], sortedHighes[-3][0], calculatedLowest)
