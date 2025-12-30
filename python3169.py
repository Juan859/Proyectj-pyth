myList = [1, 2, 3, 4, 1, 4, 2]

newList = []

for number in myList:
    if number not in newList:
        newList.append(number)

print("The list with unique elements only:")
print(newList)
