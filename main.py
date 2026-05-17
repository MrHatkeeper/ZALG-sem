import random

from Boruvka import Boruvka
from Kruskal import Kruskal


def generateInput(num: int):
    #TODO přepiš, aby to bylo obousměrné
    out = {}

    for i in range(num):
        out[i] = []

    for i in out.keys():
        selection = list(out.keys())
        selection.remove(i)
        for j in selection:
            if j < i:
                continue
            if random.random() < 0.7:
                weight = random.randint(1, 5)
                out[i].append((j, weight))
                out[j].append((i, weight))

    with open("input.txt", "w") as f:
        for k, v in out.items():
            f.write(f"{k}: {v}\n")
    return out


def parseInput():
    out = {}
    with (open("input.txt", "r") as f):
        lines = f.readlines()
        for line in lines:
            line = line.strip().split(": ")
            out[int(line[0])] = []
            edges = line[1].replace(" ", "").replace("[", "").replace("]", "").split("),")
            for edge in edges:
                if edge == "":
                    break
                edge = edge.replace("(", "").replace(")", "").split(",")
                out[int(line[0])].append((int(edge[0]), int(edge[1])))
    return out


if __name__ == '__main__':
    #generateInput(4)
    inpt = parseInput()
    """k = Kruskal(inpt)
    print(k.findSkeleton())"""
    b = Boruvka(inpt)
    print(b.findSkeleton())
