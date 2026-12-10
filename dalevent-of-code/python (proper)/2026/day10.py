from tqdm import tqdm
from time import perf_counter
from functools import cache, lru_cache
from collections import deque
from itertools import product
from heapq import heappush, heappop

with open("2026/inputs/day10.txt", "r") as file:
    grid = [list(line.strip()) for line in file.readlines()]

grid.append([])

def bfs(start: list, end, grid):
    visited = {start[0]}
    costs = {}
    queue = deque([(start, 0)])

    while queue:
        cur = queue.popleft()
        if grid[cur[0][0]][cur[0][1]] != "#":
            costs[tuple(cur[0])] = cur[1]
            if cur[0] == end:
                length = cur[1]
            for dir in directions:
                nxt = (cur[0][0]+dir[0], cur[0][1]+dir[1])
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append((nxt, cur[1]+1)) #type:ignore
    return costs, costs.get(tuple(end), -1)

def astar(starts, ends, grid, costs):
    queue = [(max(costs[i][tuple(starts[i])] for i in range(len(starts))), 0, tuple(starts))]
    visited = set()

    while queue:
        _, dist, cur = heappop(queue)
        if cur == tuple(ends):
            return dist
        if cur in visited:
            continue
        visited.add(cur)
        for dy, dx in directions:
            nxt = tuple((y+dy, x+dx) if grid[y+dy][x+dx] != "#" else (y, x) for y, x in cur)
            if nxt in visited:
                continue
            h = max(costs[i].get(nxt[i], -1) for i in range(len(starts)))
            if h == -1:
                continue
            heappush(queue, (dist+1+h, dist+1, nxt))
    return -1

offset = 0

directions = [(0,1), (1,0), (0,-1), (-1,0)]

totals = 1
totals2 = 1

for i in range(grid.count([])):
    smallgrid = []
    robots = []
    shelters = []
    total = 0

    for y in range(grid[offset:].index([])):
        for x in range(len(grid[offset+y])):
            if grid[offset+y][x] == "@":
                robots.append((y, x))
            elif grid[offset+y][x] == "S":
                shelters.append((y, x))

        smallgrid.append(grid[offset+y])
    [print("".join(line)) for line in smallgrid]
    robots.sort(key=lambda x: x[1])
    shelters.sort(key=lambda x: x[1])

    costs = []
    for i,n in enumerate(robots):
        result = bfs(shelters[i], n, smallgrid)
        costs.append(result[0])
        total += result[1]
        print(total, totals)
    totals2 *= astar(robots, shelters, smallgrid, costs) or 1
    totals *= total if total != 0 else 1
    offset += grid[offset:].index([])+1

#part2: I think there's only one valid path to shelter for each.
# Therefore we can get the bfs-found path for every robot.
# we want to basically find locations where all robots are either not going to move, or going in the right path
# e.g. #@# for one robot and the other needs to move left by 5.
#nevermind a*

print(totals, totals2)