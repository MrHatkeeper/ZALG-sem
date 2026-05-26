"""
Soubor s pomocnými funkcemi
"""


def getEdges(graph):
    """
    Funkce pro získání všechn hran v grafu pro jednodušší práci.
    :param graph: dict[int, list[tuple[int, int]]] (neorientovaný graf)
    :return: set[tuple[int, int, int]] (set hran)
    """
    out = set()
    for node in graph:
        for edge in graph[node]:
            if (min(edge[0], node), max(edge[0], node), edge[1]) not in out:
                out.add((min(edge[0], node), max(edge[0], node), edge[1]))
    return out


def getParent(node, parents):
    """
    Funkce, která najde reprezentanta komponenty.
    :param node: int (vrchol grafu)
    :param parents: list (kdo ukazuje na jaký vrchol)
    :return: int  (vrchol grafu)
    """
    if node != parents[node]:
        parents[node] = getParent(parents[node], parents)
    return parents[node]
