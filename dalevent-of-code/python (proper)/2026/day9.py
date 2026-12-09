from tqdm import tqdm
from time import perf_counter
from functools import cache, lru_cache
import math

with open("2026/inputs/day9.txt", "r") as file:
    grid = [list(line.strip()) for line in file.readlines()]

directions = [(0,1), (1,0), (0,-1), (-1,0)]

def is_valid(y,x):
    return (0<=y<len(grid) and 0<=x<len(grid[y]))

pipe_connections = {
    "F": [0, 1],
    "7": [1, 2],
    "L": [0, 3],
    "J": [2, 3],
    "|": [1, 3],
    "-": [0, 2],
}

reverse_pipe_connections = {
    tuple(v): k for k, v in pipe_connections.items()
}

print_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    ".": 0,
    "#": 0,
}

new_potentials = 1

while new_potentials != 0:
    new_potentials = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):

            if grid[y][x] != ".":
                continue
            
            forced_connections = [0,0,0,0]
            forced_no_connections = [0,0,0,0]

            for current_side,d in enumerate(directions):
                if is_valid(y+d[0], x+d[1]) and grid[y+d[0]][x+d[1]] in pipe_connections:
                    if ((current_side + 2) % 4) in pipe_connections[grid[y+d[0]][x+d[1]]]:
                        forced_connections[current_side] = 1
                    else:
                        forced_no_connections[current_side] = 1
                elif is_valid(y+d[0], x+d[1]) and grid[y+d[0]][x+d[1]] == ".":
                    pass
                else:
                    forced_no_connections[current_side] = 1
            
            #print(forced_no_connections, forced_connections, y, x)
            if len([k for k in forced_connections if k != 0]) == 2:
                indexes = [i for i, v in enumerate(forced_connections) if v == 1]
                pipe = reverse_pipe_connections[tuple(sorted(indexes))]
                grid[y][x] = pipe
                new_potentials += 1
            elif len([k for k in forced_no_connections if k != 0]) == 2:
                indexes = [i for i, v in enumerate(forced_no_connections) if v == 0]
                pipe = reverse_pipe_connections[tuple(sorted(indexes))]
                grid[y][x] = pipe
                new_potentials += 1
    # [print("".join(l)) for l in grid]
    # print()

part1grid = [[print_times.get(cell, cell) for cell in row] for row in grid]
# [print("".join(str(l))) for l in grid]
# print()
print_time = 0

for a in range(len(part1grid)):
    for b in range(len(part1grid[a])):
        print_time += part1grid[a][b]*(1+a+1000*b) #type: ignore

print(print_time)

new_potentials = 1

while new_potentials != 0:
    new_potentials = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):

            if grid[y][x] != ".":
                continue
            
            forced_connections = [0,0,0,0]
            forced_no_connections = [0,0,0,0]

            for current_side,d in enumerate(directions):
                if is_valid(y+d[0], x+d[1]) and grid[y+d[0]][x+d[1]] in pipe_connections:
                    if ((current_side + 2) % 4) in pipe_connections[grid[y+d[0]][x+d[1]]]:
                        forced_connections[current_side] = 1
                    else:
                        forced_no_connections[current_side] = 1
                elif is_valid(y+d[0], x+d[1]) and grid[y+d[0]][x+d[1]] == ".":
                    pass
                else:
                    forced_no_connections[current_side] = 1

            if sum(forced_connections) == 1 and sum(r.count(".") for r in grid) > 2:
                cy, cx = y, x
                side = forced_connections.index(1)
                while True:
                    cy, cx = cy + directions[side][0], cx + directions[side][1]
                    if grid[cy][cx] == ".":
                        break
                    side = [s for s in pipe_connections[grid[cy][cx]] if s != (side + 2) % 4][0]
                if abs(cy - y) + abs(cx - x) == 1:
                    forced_no_connections[directions.index((cy - y, cx - x))] = 1
            
            #print(forced_no_connections, forced_connections, y, x)
            if len([k for k in forced_connections if k != 0]) == 2:
                indexes = [i for i, v in enumerate(forced_connections) if v == 1]
                pipe = reverse_pipe_connections[tuple(sorted(indexes))]
                grid[y][x] = pipe
                new_potentials += 1
            elif len([k for k in forced_no_connections if k != 0]) == 2:
                indexes = [i for i, v in enumerate(forced_no_connections) if v == 0]
                pipe = reverse_pipe_connections[tuple(sorted(indexes))]
                grid[y][x] = pipe
                new_potentials += 1
    # [print("".join(l)) for l in grid]
    # print()

part2grid = [[print_times.get(cell, cell) for cell in row] for row in grid]
# [print("".join(str(l))) for l in grid]
# print()
print_time = 0

for a in range(len(part2grid)):
    for b in range(len(part2grid[a])):
        print_time += part2grid[a][b]*(1+a+1000*b) #type: ignore

print(print_time)


# part 2:
# make a dictionary of possibilities for every '.'
# look at each possibility and see if its neighbours support it in one of their possibilities
# keep iterating until the dictionary doesn't change
# neeever mind thats not working
# possibilities = {}

# for y in range(len(grid)):
#     for x in range(len(grid[y])):
#         if grid[y][x] != ".":
#             continue
#         if x==5 and y==3:
#             print("Hi")
#         forced_connections = [0,0,0,0]
#         forced_no_connections = [0,0,0,0]
#         posses = ["F", "7", "L", "|", "-", "J"]
#         for current_side,d in enumerate(directions):
#             if is_valid(y+d[0], x+d[1]) and grid[y+d[0]][x+d[1]] in pipe_connections:
#                 if ((current_side + 2) % 4) in pipe_connections[grid[y+d[0]][x+d[1]]]:
#                     forced_connections[current_side] = 1
#                 else:
#                     forced_no_connections[current_side] = 1
#             elif is_valid(y+d[0], x+d[1]) and grid[y+d[0]][x+d[1]] == ".":
#                 pass
#             else:
#                 forced_no_connections[current_side] = 1
#         no_c_indices = [i for i, val in enumerate(forced_no_connections) if val == 1]
#         c_indices = [i for i, val in enumerate(forced_connections) if val == 1]

#         posses = [p for p in posses if (not any(i in pipe_connections[p] for i in no_c_indices) and (all(i in pipe_connections[p] for i in c_indices)))]
#         print(forced_connections, no_c_indices, posses, x, y)