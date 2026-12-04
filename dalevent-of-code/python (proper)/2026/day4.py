from tqdm import tqdm
from copy import deepcopy
from collections import defaultdict

with open("2026/inputs/day4.txt", "r") as file:
    part1 = [l.strip() for l in file.readlines()]
    part2 = ["".join(part1)]
print(part2)
def check(lst):
    d = defaultdict(set)
    for x in lst:
        d[type(x)].add(x)
    return all(len(v) == 1 for v in d.values())

def findminrepeats(string:list):
    for i in tqdm(range(1,len(string)+1)):
        nstring = deepcopy(string)
        dictionary = {}
        for k in range(len(nstring)):
            if nstring[k] == "?":
                nstring[k] = k%i
            dictionary.setdefault(k%i, []).append(nstring[k])
        #make a dict of each element in the repeat and all its members in the list. check theyre all valid
        valid = True
        for key,value in dictionary.items():
            if check(value) == False:
                valid = False
                break
        if valid:
            return i
    return -1

p1sum = 0
p2sum = 0
for line in tqdm(part1):
    p1sum += findminrepeats(list(line))

for line in tqdm(part2):
    p2sum += findminrepeats(list(line))

print(p1sum,p2sum)