from tqdm import tqdm
from time import perf_counter
from functools import cache, lru_cache
from collections import defaultdict, deque
from heapq import heappop, heappush
#each tile has different ways to move, store them
# right is 0 up is 1 left is 2 down is 3

#the hallway entrances are always middle of the sides (2,0), (0,2), (2,4), (4,2)
#                                             top,   left, bottom, right
####strategy:
# start by BFSing each mundane room from each hallway, to see what
# other hallways can be accessed from the hallway. For each room
# it should be like: {
#   "T": {
#       (0,1): [(1,0,cost),(-1,0,cost)]
#       }
#}
#thus we can precompute the individual room distances
#
#what seems to be the 'trick' today is that it looks like the only
# valid paths between rooms start and end in the middle hallways

with open("2026/inputs/day12.txt", "r") as file:
    lines = [line.strip() for line in file if line.strip()]

rooms = {}
doorXY = [(9,0), (0,9), (9,18), (18,9)]

directions = [(0,-1), (-1,0), (0,1), (1,0)]

for i in range(0, len(lines), 39):
    letter = lines[i].split('"')[1]
    rooms[letter] = (lines[i+1:i+20], lines[i+20:i+39])

def getMundaneDistances(grid): #bfs
    res = [{} for i in range(4)]
    for i,(x,y) in enumerate(doorXY):
        if grid[y][x] != ".":
            continue
        visited = {(x,y)}
        queue = deque([(x,y,0)])

        while queue:
            cx,cy,cost = queue.popleft()

            if (cx,cy) != (x,y) and (cx,cy) in doorXY:
                res[i][doorXY.index((cx,cy))] = cost

            for dir in directions:
                nx, ny = cx+dir[0], cy+dir[1]
                if 0 <= nx < 19 and 0 <= ny < 19 and grid[ny][nx] == "." and (nx,ny) not in visited:
                    visited.add((nx,ny))
                    queue.append((nx,ny,cost+1))
    return res

def getRecursiveDistances(recursive, dists): #djikstra
    res = []

    for startSide, (sx, sy) in enumerate(doorXY):
        startState = (sx, sy, startSide)
        best = {startState: 0}
        queue = [(0, sx, sy, startSide)]
        distances = {}

        while queue:
            cost, x, y, entrySide = heappop(queue)
            state = (x, y, entrySide)
            if cost > best[state]: #dont revisit stale queue items
                continue
            letter = recursive[y][x]

            if (x,y) in doorXY:
                exitSide = doorXY.index((x, y))
                dist = dists[letter][entrySide].get(exitSide)
                if dist:
                    total = cost + dist
                    distances[exitSide] = min(total, distances.get(exitSide, float("inf")))

            for exitSide, distance in dists[letter][entrySide].items():
                dx, dy = directions[exitSide]
                nx, ny = x + dx, y + dy
                if not (0 <= nx < 19 and 0 <= ny < 19): continue
                next_entry = (exitSide + 2) % 4
                next_state = (nx, ny, next_entry)
                new_cost = cost + distance + 1
                if new_cost < best.get(next_state, float("inf")):
                    best[next_state] = new_cost
                    heappush(queue, (new_cost, nx, ny, next_entry))
        res.append(distances)
    return res

roomDists = {}
for letter, (recursive, mundane) in rooms.items():
    roomDists[letter] = getMundaneDistances(mundane)

for level in range(2,11):
    newroomDists = {}
    for letter, (recursive, mundane) in rooms.items():
        newroomDists[letter] = getRecursiveDistances(recursive,roomDists)
    roomDists = newroomDists

print(roomDists["T"][1].get(3))



