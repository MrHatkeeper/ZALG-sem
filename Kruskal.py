import Utils


class Kruskal:
    def __init__(self, graph):
        """
        :param graph: dict[int, tuple[int, int]] (neorientovaný graf ze vstupu)
        """
        self.graph = graph
        self.skeleton = {node: [] for node in graph}
        self.parents = {node: node for node in graph}
        self.edges = sorted(Utils.getEdges(self.graph), key=lambda x: x[2])

    def findSkeleton(self):
        """
        Samotný algoritmus pro hledání minimální kostry grafu.
        :return: dict[int, tuple[int, int]] (minimální kostra graf).
        """
        for edge in self.edges:
            if Utils.getParent(edge[1], self.parents) != Utils.getParent(edge[0], self.parents):
                self.skeleton[edge[0]].append([edge[1], edge[2]])
                self.skeleton[edge[1]].append([edge[0], edge[2]])
                self.parents[Utils.getParent(edge[1], self.parents)] = Utils.getParent(edge[0], self.parents)
        return self.skeleton
