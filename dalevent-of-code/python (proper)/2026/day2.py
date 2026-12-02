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

ints = [key[x] for x in lines]

p2ints = sorted(ints, key=lambda x:(x-2)%6+1, reverse=True)

for part in [ints,p2ints]:
    total=0
    for i in range(len(part)):
        if i>=1:
            if (part[i]<=part[i-1]):
                total += 6 + part[i] - part[i-1]
            else:
                total += part[i]-part[i-1]
        else:
            if part[i] == 1:
                total += 6
            else:
                total += part[i]-1
    print(total)