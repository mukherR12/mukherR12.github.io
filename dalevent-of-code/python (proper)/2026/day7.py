from tqdm import tqdm
from time import perf_counter
import math
import numpy as np;
from collections import defaultdict
import z3

with open("2026/inputs/day7.txt", "r") as file:
    lines = [line.strip() for line in file.readlines()]

points = defaultdict(list)

start = perf_counter()

for line in lines:
    if "is at" in line:
        key = line.split("is at")[0].strip()
        value = [tuple(map(int, line.split("is at")[1].split(","))), "ORIGIN"]
    elif "from" in line:
        key = line.split("is")[0].strip()
        value = [tuple(map(int, line.split(" ")[2].split(","))), line.split(" ")[4].strip()]
    else:
        key = line.split("is between")[0].strip()
        value = line.split("is between")[1].strip().split(" and ")
    points[key].append(value)

#print(points.items())

#part1
def findPos(key):
    #print(points[key])
    if points[key][0][1] == 'ORIGIN':
        return points[key][0][0]
    elif type(points[key][0][0]) == str:
        return tuple((x + y) / 2 for x, y in zip(findPos(points[key][0][0]), findPos(points[key][0][1])))
    else:
        return tuple((x+y) for x,y, in zip(points[key][0][0], findPos(points[key][0][1])))

position = findPos('SHOVEL')

end = perf_counter()

print(position)
print(f"Execution time: {(end-start)*1000:.3f} ms")
#part2
# turn everything into linear equations:
# is at: xi = x; yi = y
# is from: xi = x + inputx; yi = y + inputy
# is between: 2xi = inputxa + inputxb; 2yi = inputya + inputyb

X = {}
Y = {}

def var(k):
    if k not in X:
        X[k], Y[k] = z3.Real(f"x_{k}"), z3.Real(f"y_{k}")
    return X[k], Y[k]

start = perf_counter()

s = z3.Solver()

for key,entries in points.items():
    kx,ky = var(key)
    for a,b in entries:
        if b == "ORIGIN":
            s.add(kx==a[0],ky==a[1])
        elif type(a) == str:
            ax,ay = var(a)
            bx,by = var(b)
            s.add(2*kx == ax+bx, 2*ky == ay+by)
        else:
            bx,by = var(b)
            s.add(kx == a[0] + bx, ky == a[1] + by)

if s.check() == z3.sat:
    model = s.model()
    print(model.eval(X["X"]), model.eval(Y["X"]))

end = perf_counter()

print(f"Execution time: {(end-start)*1000:.3f} ms")
