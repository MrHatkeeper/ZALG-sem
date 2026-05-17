from math import inf


class Boruvka:
    def __init__(self, inpt):
        self.graph = inpt
        self.components = {}
        self.skeleton = {}

        self.setup()

    def findSkeleton(self):
        while len(self.components) > 1:
            cheapestEdges = set()
            for component in self.components:
                cheapestEdges.add(self.getCheapestEdge(component))
            for cheapestEdge in cheapestEdges:
                self.skeleton[cheapestEdge[0]].append([cheapestEdge[1], cheapestEdge[2]])
                self.skeleton[cheapestEdge[1]].append([cheapestEdge[0], cheapestEdge[2]])
                parent1 = self.getParent(cheapestEdge[1])
                parent0 = self.getParent(cheapestEdge[0])
                self.components[parent0] += self.components[parent1]
                self.components.pop(parent1, None)
                print(self.components)
        return self.skeleton

    def getParent(self, child):
        for parent in self.components:
            if child in self.components[parent]:
                return parent
        return None

    def getCheapestEdge(self, component):
        cheapestEdge = (-1, -1, inf)
        for findingComponent in self.components[component]:
            edges = self.graph[findingComponent]
            for edge in edges:
                if edge[0] not in self.components[component] and edge[1] < cheapestEdge[2]:
                    cheapestEdge = (min(findingComponent, edge[0]), max(findingComponent, edge[0]), edge[1])
        return cheapestEdge

    def setup(self):
        for node in self.graph.keys():
            self.components[node] = [node]
            self.skeleton[node] = []
