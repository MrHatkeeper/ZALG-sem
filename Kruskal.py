class Kruskal:
    def __init__(self, graph):
        self.graph = graph
        self.skeleton = {}
        self.edges = set()
        self.parents = {}

        self.setup()

    def findSkeleton(self):
        for edge in self.edges:
            if self.getParent(edge[1]) != self.getParent(edge[0]):
                self.skeleton[edge[0]].append([edge[1], edge[2]])
                self.skeleton[edge[1]].append([edge[0], edge[2]])
                self.parents[self.getParent(edge[1])] = self.getParent(edge[0])
        return self.skeleton

    def getParent(self, node):
        if node != self.parents[node]:
            self.parents[node] = self.getParent(self.parents[node])
        return self.parents[node]

    def setup(self):
        for node in self.graph:
            self.skeleton[node] = []
            self.parents[node] = node
            for edge in self.graph[node]:
                if (min(edge[0], node), max(edge[0], node), edge[1]) not in self.edges:
                    self.edges.add((min(edge[0], node), max(edge[0], node), edge[1]))
        self.edges = sorted(self.edges, key=lambda x: x[2])
