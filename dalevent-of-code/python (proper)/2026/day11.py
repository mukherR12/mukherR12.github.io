# from tqdm import tqdm
from time import perf_counter
from functools import cache, lru_cache

with open("2026/inputs/day10.txt", "r") as file:
    lines = [line.strip().split() for line in file.readlines()]

acc = 2026


def calculateLine(line, acc):
    if len(line) >= 6:
        if line[7] == ">":
            if acc <= int(line[8]):
                return acc
        elif line[7] == "<":
            if acc >= int(line[8]):
                return acc
    if line[3] == "+":
        acc += int(line[4])
    elif line[3] == "-":
        acc = int(line[2]) - acc
    return acc


for i, line in (enumerate(lines)):
    acc = calculateLine(line, acc)
print(acc)

##part2: go backwards. for each if statement, it splits into 2 cases
# (doesn't change or does change). For each split, evaluate whether
# each case is possible.

p2lines = list(reversed(lines))


def calculateLineRangeReverse(line, range):
    res = (0,0)
    if line[3] == "+":
        res = (range[0] - int(line[4]), range[1] - int(line[4]))
    elif line[3] == "-":
        res = (int(line[2]) - range[1], int(line[2]) - range[0])
    return res

def mergeRanges(ranges):
    merged = []
    for lowest, highest in sorted(ranges):
        if len(merged) != 0 and lowest <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], highest))
        else: merged.append((lowest,highest))
    return merged

def solve2():
    ranges = [(2026,2026)]

    for i, line in enumerate(p2lines):
        nranges = []
        for range in ranges:
            newrange = calculateLineRangeReverse(line, range)
            if len(line) < 6:
                nranges.append(newrange)
                continue

            if line[7] == ">":
                appliedRange = (max(newrange[0], int(line[8])+1), newrange[1])
                skippedRange = (range[0], min(range[1], int(line[8])))
            else:
                appliedRange = (newrange[0], min(newrange[1], int(line[8])-1))
                skippedRange = (max(range[0], int(line[8])), range[1])
            if appliedRange[0] <= appliedRange[1]:
                nranges.append(appliedRange)
            if skippedRange[0] <= skippedRange[1]:
                nranges.append(skippedRange)
        ranges = mergeRanges(nranges)
    return ranges

# def solve():
#     cases = {2026}
#     for i, line in enumerate(p2lines):
#         ncases = set()
#         if len(line) >= 6:
#             if line[7] == ">":
#                 for case in cases:
#                     res = calculateLineReverse(line, case)
#                     if res > int(line[8]):
#                         ncases.add(res)
#                     if case <= int(line[8]):
#                         ncases.add(case)
#             elif line[7] == "<":
#                 for case in cases:
#                     res = calculateLineReverse(line, case)
#                     if res < int(line[8]):
#                         ncases.add(res)
#                     if case >= int(line[8]):
#                         ncases.add(case)
#         else:
#             for case in cases:
#                 ncases.add(calculateLineReverse(line, case))
#         cases = ncases
#         print(i, cases)
#     return cases

# far too slow. maybe we can just store the ranges? lots of ranges possible
# first range = {2026,2026}
# for each range, store lowest and highest member
# for the additions, just add to both low and high
# for the subtractions, high becomes low and low becomes high
# for the conditionals, check the limit where its true
# split the range at that limit
# modify the range that satisfies the condition and leave the other range alone
# after doing everything, run through all the ranges and merge the ones that are next to each other

total = 0

output = solve2()

for out in output:
    total += out[1] - out[0] + 1

print(total)