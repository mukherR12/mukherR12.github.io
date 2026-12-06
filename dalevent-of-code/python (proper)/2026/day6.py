from tqdm import tqdm
from time import perf_counter
from itertools import combinations
from functools import lru_cache
import networkx as nx;
import matplotlib.pyplot as plt
import math
import numpy as np; 

with open("2026/inputs/day6.txt", "r") as file:
    lines = [line.strip().split("-") for line in file.readlines()]
    lines = [[line[0],line[1].split(",")] for line in lines]

#part1: welp its graph traversal so python import thingdoer thingdoer.doThing() time
graph = nx.Graph(dict(lines)) #type: ignore

nx.set_edge_attributes(graph, 1.0, "length") # type: ignore

coords = {
    "1": (47.0, 30.0),
    "2": (29.0, 59.0),
    "3": (56.0, 35.0),
}

nx.set_node_attributes(graph, coords, "coord")

#part2: calculate an average scale factor, then apply it to the whole graph

pairs = list(combinations(coords, 2))
separations, dists = [], []
for a, b in pairs:
    separation = nx.shortest_path_length(graph, a, b)
    d = math.dist(coords[a], coords[b])
    separations.append(separation)
    dists.append(d)
    print(separation,d,d/separation)

scale = sum(d / sep for sep, d in zip(separations, dists)) / len(separations)
print("scale:", scale)

nx.set_edge_attributes(graph, scale, "length") # type: ignore

pos = nx.kamada_kawai_layout(graph)

nx.draw(graph, pos=pos)
plt.show()

#print(lines)

#part1 soln
print(nx.center(graph))

#aaa it can be translated as well as rotated and scales
#transform matrix with translation
a, b = list(coords)[:2]

transform = np.linalg.solve( #admittedly this isnt purely my own brainpower this is a bit of stack overflowing and reddit
    np.column_stack(([pos[k] for k in coords], np.ones(3))),
    list(coords.values())
)

result = np.append(pos["2026"],1) @ transform

#part2 soln: round to nearest int
print(result)

