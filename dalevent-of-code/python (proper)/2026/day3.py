from math import gcd
from tqdm import tqdm

with open("2026/inputs/day3.txt", "r") as file:
    lines = list([list(str.strip()) for str in file.readlines()])

total = 0
##part1
for a in tqdm(range(len(lines))):
    for b in range(len(lines[a])):
        if lines[a][b] == "#":
            for i in range(1, min(len(lines)-a, len(lines[a])-b)):
                if lines[a][b+i] == "#" and lines[a+i][b] == "#" and lines[a+i][b+i] == "#":
                    total += 1
print(total)

##part2: generate manhattan points, for each manhattan point go through chasing 90deg angles?? maybe?
##vector brute force mmmmmmmmmmmm

def is_valid(x, y): return 0 <= y < len(lines) and 0 <= x < len(lines[0])

def generateManhattanPoints(x, y, r, grid):
    points = []
    for dx in range(-r, r + 1):
        dy = r - abs(dx)
        for dy in set([dy, -dy]):
            nx, ny = x + dx, y + dy
            if is_valid(nx, ny) and grid[ny][nx] == "#":
                points.append((nx, ny))
    return points

total = 0
squares = set()
for a in tqdm(range(len(lines))):
    for b in range(len(lines[a])):
        if lines[a][b] != "#":
            continue

        A = (b, a)
        for dx in range(-len(lines[0]), len(lines[0])):
            for dy in range(-len(lines), len(lines)):
                if dx == 0 and dy == 0: continue
                B = (b + dx, a + dy)
                C = (b - dy, a + dx)
                D = (b + dx - dy, a + dy + dx)
                if not all(is_valid(x, y) for x, y in [B, C, D]): continue
                if all(lines[y][x] == "#" for x, y in [A, B, C, D]):
                    square = tuple(sorted([A, B, C, D]))
                    squares.add(square)

print(len(squares))