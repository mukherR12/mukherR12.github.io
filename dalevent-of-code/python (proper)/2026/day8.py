from tqdm import tqdm
from time import perf_counter
from functools import cache, lru_cache
import math

with open("2026/inputs/day8.txt", "r") as file:
    lines = [line.strip().split(": ")[1] for line in file.readlines()]

seed = lines[0]
target_len = int(lines[1]) + int(lines[2])
target_start = int(lines[1])
ps_len = int(lines[2])

step = 1

#part 1
seed = seed + seed[0]

while len(seed) < target_len:
    seed = seed + seed[2*step-2:step-2:-1]
    step+=1
print(seed[target_start-1:target_len-1])

#part2:
target_len += 100000000000000
target_start += 100000000000000
seed = lines[0]
step = 1
#each step is n(n+1)/2
n = math.floor((math.sqrt(1+8*(target_len+5))-1) / 2) + 1
print(n)

@cache
def getchar(i, seed):
    while i >= len(seed):
        diff = i-len(seed)
        step = math.floor((math.sqrt(1 + 8*diff)-1) / 2) + 1
        offset = i-(len(seed) + step*(step-1)//2)
        i = 2*step-offset-2
    return seed[i]

base = lines[0]

str = "".join(getchar(i, seed) for i in range(target_start-1, target_len-1))
print(str)
