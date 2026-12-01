file = open("day1/input.txt", "r")
lines = file.readlines()

from collections import Counter

occurrences = {}

for line in lines:
    number = int(line.strip())
    if number in occurrences:
        occurrences[number] += 1
    else:
        occurrences[number] = 1

print (Counter(occurrences).most_common()[-3:])