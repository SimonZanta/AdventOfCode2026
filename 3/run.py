f = open('input.txt', 'r')

content = f.read()

f.close()

mapLines = content.splitlines()
map = []

for i in mapLines:
    map.append(list(i))

numberOfSquares = 0

print(mapLines)

for lineIndex, mapLine in enumerate(map):
    for charIndex, char in enumerate(mapLine):
        numberOfDownLookups = []
        if char == '#':
            mapLineFromCurrent = mapLine[charIndex:]
            currentCharsToLeft = 0
            print(mapLineFromCurrent)
            for index, charLookup in enumerate(mapLineFromCurrent):
                print(charLookup + ' ' + str(index) + ' ' + str(len(mapLineFromCurrent) - 1))
                if charLookup == '#' and index < len(mapLineFromCurrent) - 1:
                    numberOfDownLookups.append(currentCharsToLeft)
                currentCharsToLeft = currentCharsToLeft + 1

        # print(numberOfDownLookups)
        # for offset in numberOfDownLookups:
        #     if map[lineIndex + offset][charIndex] == '#' and map[lineIndex + offset][charIndex + offset] == '#':
        #        numberOfSquares += numberOfSquares

# print(numberOfSquares)
