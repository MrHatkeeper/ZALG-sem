import Utils


class Boruvka:
    def __init__(self, inpt):
        """
        :param inpt: dict[int, tuple[int, int]] (neorientovaný graf ze vstupu)
        """
        self.graph = inpt
        self.skeleton = {node: [] for node in inpt}
        self.parents = {node: node for node in inpt}
        self.edges = Utils.getEdges(self.graph)

        self.components = len(self.parents)

    def findSkeleton(self):
        while self.components > 1:
            bestEdges = {}

            for edge in self.edges:
                parentU = Utils.getParent(edge[0], self.parents)
                parentV = Utils.getParent(edge[1], self.parents)

                if parentU == parentV:
                    continue

                if parentU not in bestEdges.keys() or edge[2] < bestEdges[parentU][2]:
                    bestEdges[parentU] = edge
                if parentV not in bestEdges.keys() or edge[2] < bestEdges[parentV][2]:
                    bestEdges[parentV] = edge

            for edge in bestEdges.values():
                parentU = Utils.getParent(edge[0], self.parents)
                parentV = Utils.getParent(edge[1], self.parents)

                if parentU != parentV:
                    self.skeleton[edge[0]].append([edge[1], edge[2]])
                    self.skeleton[edge[1]].append([edge[0], edge[2]])
                    self.parents[parentV] = parentU
                    self.components -= 1

        return self.skeleton
