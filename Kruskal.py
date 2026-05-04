class Kruskal:
    def __init__(self, graph):
        self.graph = graph
        self.skeleton = {}
        self.edges = set()
        self.components = {}

        self.setup()


    def findSkeleton(self):
        for edge in self.edges:
            if self.findRoot(edge[1]) != self.findRoot(edge[0]):
                self.skeleton[edge[0]].append([edge[1], edge[2]])
                self.skeleton[edge[1]].append([edge[0], edge[2]])
                self.components[self.findRoot(edge[1])] = self.findRoot(edge[0])                
        return self.skeleton

    def findRoot(self, x):
        if self.components[x] != x:
            return self.findRoot(self.components[x])
        return self.components[x]

    def setup(self):
        for node in self.graph:
            self.skeleton[node] = []
            self.components[node] = node
            for edge in self.graph[node]:
                if (min(edge[0], node), max(edge[0], node), edge[1]) not in self.edges:
                    self.edges.add((min(edge[0], node), max(edge[0], node), edge[1]))
        self.edges = sorted(self.edges, key=lambda x: x[2])
