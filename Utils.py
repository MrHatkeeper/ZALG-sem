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


def getParent(node, root):
    """
    Funkce, která najde reprezentanta komponenty.
    :param node: int (vrchol grafu)
    :param root: list (kdo ukazuje na jaký vrchol)
    :return: int  (vrchol grafu)
    """
    if node != root[node]:
        root[node] = getParent(root[node], root)
    return root[node]
