with open("2026/inputs/day2.txt", "r") as file:
    lines = list(file.read())

key = {
    "r":1,
    "o":2,
    "y":3,
    "g":4,
    "b":5,
    "v":6
}

ints = [1]+[key[x] for x in lines]

p2ints = sorted(ints, key=lambda x:(x-2)%6+1, reverse=True)

for part in [ints,p2ints]:
    total = sum((part[i] - part[i-1] - 1) % 6 + 1 for i in range(1,len(part)))
    print(total)