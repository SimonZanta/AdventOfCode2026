f = open('input.txt', 'r')

content = f.read()

f.close()

program = list(content.strip())
distance = list('roygbv')
currentIndex = 0

steps = 0

itemsWithValues = {'r':0, 'o':0, 'y':0,'g':0, 'b':0, 'v':0}

for i in program:
    itemsWithValues[i] = itemsWithValues[i] + 1

# {'r': 2, 'o': 0, 'y': 2, 'g': 0, 'b': 2, 'v': 0}
print(itemsWithValues)

sorted = []

def sortItemInPlace(items):
    for key, value in items:
        if(value != 0):
            for i in range(value):
                sorted.append(key)

            itemsWithValues.pop(key)
            break



for i in range(6):
    sortItemInPlace(itemsWithValues.items())
    if(i == 0):
        itemsWithValues = dict(reversed(itemsWithValues.items()))

finalProgram = ''.join(sorted)
print(finalProgram)

for index,i in enumerate(distance):
    if(index != 0):
        if(currentIndex == len(finalProgram)):
            break

        if(i == finalProgram[currentIndex]):
            currentIndex = currentIndex + 1

        steps = steps + 1

        if(i == distance[-1]):
            distance.extend(list('roygbv'))

print(steps)
