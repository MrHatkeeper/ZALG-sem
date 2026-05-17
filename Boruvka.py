from math import inf


class Boruvka:
    def __init__(self, inpt):
        self.graph = inpt
        self.parents = {}
        self.edges = set()
        self.skeleton = {}

        self.setup()
        self.components = len(self.parents)

    def findSkeleton(self):
        while self.components > 1:
            bestEdges = {}

            for edge in self.edges:
                parentU = self.getParent(edge[0])
                parentV = self.getParent(edge[1])

                if parentU == parentV:
                    continue

                if parentU not in bestEdges.keys() or edge[2] < bestEdges[parentU][2]:
                    bestEdges[parentU] = edge
                if parentV not in bestEdges.keys() or edge[2] < bestEdges[parentV][2]:
                    bestEdges[parentV] = edge

            for edge in bestEdges.values():
                parentU = self.getParent(edge[0])
                parentV = self.getParent(edge[1])

                if parentU != parentV:
                    self.skeleton[edge[0]].append([edge[1], edge[2]])
                    self.skeleton[edge[1]].append([edge[0], edge[2]])
                    self.parents[parentV] = parentU
                    self.components -= 1

        return self.skeleton

    def getParent(self, node):
        if node != self.parents[node]:
            self.parents[node] = self.getParent(self.parents[node])
        return self.parents[node]

    def setup(self):
        for node in self.graph.keys():
            self.parents[node] = node
            self.skeleton[node] = []
            for edge in self.graph[node]:
                if (min(edge[0], node), max(edge[0], node), edge[1]) not in self.edges:
                    self.edges.add((min(edge[0], node), max(edge[0], node), edge[1]))
