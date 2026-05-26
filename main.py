import random

from Boruvka import Boruvka
from Kruskal import Kruskal


def generateInput(num: int):
    """
    Funkce vytvoří vstupní data (neorientovaný graf) a uloží je do souboru "input.txt". Pro každý vrchol vytvoří náhodný počet hran.
    :param num: počet vrcholů pro vytvoření
    :return: dict[int, tuple[int] (neorientovaný graf)
    """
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


def generateOutput(out: dict, algo: str):
    """
    Funkce pro zapsání výstupu algoritmů do soborů outputBoruvka.txt a outputKruskal.txt.
    :param out: nezformátovaná minimální kostra grafu
    :param algo: typ algoritmu, kterým byla kostra vyhodnocována
    """
    if algo == "k":
        with open("outputKruskal.txt", "w") as f:
            for k, v in out.items():
                f.write(f"{k}: {v}\n")
    if algo == "b":
        with open("outputBoruvka.txt", "w") as f:
            for k, v in out.items():
                f.write(f"{k}: {v}\n")


def parseInput():
    """
    Funkce pro zformátování vstupního grafu pro algoritmy.
    :return: dict[int, tuple[int, int]]
    """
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
    generateInput(9)
    inpt = parseInput()
    k = Kruskal(inpt)
    b = Boruvka(inpt)
    kSkeleton = k.findSkeleton()
    bSkeleton = b.findSkeleton()
    print("Kruskal: ", kSkeleton)
    print("Borůvka: ", bSkeleton)
    generateOutput(bSkeleton, "b")
    generateOutput(kSkeleton, "k")
