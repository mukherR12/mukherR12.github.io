from itertools import product
from tqdm import tqdm
from collections import defaultdict
from time import perf_counter
from functools import lru_cache

with open("2026/inputs/day5.txt", "r") as file:
    line = file.read().strip().split()

#part1 - naive brute force, would probably take a while for part2

start = perf_counter()

combs = [combo for r in range(1, 4) for combo in product(line, repeat=r)]
total = 0
nums = []

for i,comb in enumerate(combs):
    num = 0
    for i,n in enumerate(comb):
        if "bksp" in n:
            if len(str(num)) > 1:
                num = int(str(num)[:-1])
            else:
                num=0
        elif "oct" in n:
            num = int(str(oct(int(num)))[2:])
        elif "->" in n:
            num = int(str(num).replace(n[1], n[-2]))
        elif "/" in n:
            num = int(num) // int(n[-2])
        elif "*" in n:
            num = int(num)*int(n[-2])
        else:
            num = int(str(num) + n[-2])
    nums.append(num)
    #if num!= 0: print(num)
nums = list(set(nums))

end = perf_counter()

print(sum(nums))
print(f"Execution time: {(end-start)*1000:.3f} ms")

#part2: instead of calculating all the possibilities first, we maintain a dictionary of num:moves
#each iteration we step through every possibility for every num in the dictionary, until we reach a point where the dictionary doesnt change.

possibilities = defaultdict(list)

possibilities[0] = []

@lru_cache
def solve():
    changed = True
    while changed:
        og = possibilities.copy()
        for n,moves in list(possibilities.items()):
            for newmove in line:
                num = n
                if "bksp" in newmove:
                    if len(str(num)) > 1:
                        num = int(str(num)[:-1])
                    else:
                        num=0
                elif "oct" in newmove:
                    num = int(str(oct(int(num)))[2:])
                elif "->" in newmove:
                    num = int(str(num).replace(newmove[1], newmove[-2]))
                elif "/" in newmove:
                    num = int(num) // int(newmove[-2])
                elif "*" in newmove:
                    num = int(num)*int(newmove[-2])
                else:
                    num = int(str(num) + newmove[-2])
                if num < 10000:
                    possibilities[num] = moves + [newmove]
        if possibilities.keys() == og.keys():
            changed = False

start = perf_counter()
solve()
end = perf_counter()

print(sum(possibilities.keys()))
print(f"Execution time: {(end-start)*1000:.3f} ms")
