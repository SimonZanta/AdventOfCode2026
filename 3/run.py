f = open('input.txt', 'r')

content = f.read()

f.close()

mapLines = content.splitlines()
map = []

for i in mapLines:
    map.append(list(i))

numberOfSquares = 0

for lineIndex, mapLine in enumerate(map):
    if(lineIndex < len(map) - 1):
        for charIndex, char in enumerate(mapLine):
            numberOfDownLookups = []
            if char == '#' and charIndex < len(mapLine) - 1:
                mapLineFromCurrent = mapLine[charIndex+1:]
                currentCharsToLeft = 1
                for index, charLookup in enumerate(mapLineFromCurrent):
                    if charLookup == '#':
                        numberOfDownLookups.append(currentCharsToLeft)
                    currentCharsToLeft = currentCharsToLeft + 1

            for offset in numberOfDownLookups:
                # print(map[lineIndex + offset][charIndex + offset])
                lineOffset = lineIndex + offset
                charOffset = charIndex + offset
                if lineOffset < len(map) and charOffset < len(map[lineOffset]) and map[lineOffset][charIndex] == '#' and map[lineOffset][charOffset] == '#':
                    numberOfSquares = 1 + numberOfSquares

print(numberOfSquares)
