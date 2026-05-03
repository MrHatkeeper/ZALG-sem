class Kruskal:
    def __init__(self, graph):
        self.graph = graph
        self.skeleton = {}
        self.edges = []

    def findSkeleton(self):
        self.setup()
        for edge in self.edges:
            if edge[1] not in self.findSet(edge[0]):
                self.skeleton[edge[0]].append((edge[1], edge[2]))
        return self.skeleton

    def findSet(self, start):
        out = set()
        out.add(start)
        q = [start]
        while q:
            connectedNodes = self.getConnectedNodes(q[0])
            for node in connectedNodes:
                if node not in out:
                    out.add(node)
                    q.append(node)
            q.pop(0)
        return out

    def getConnectedNodes(self, finding):
        out = set()
        for node in self.skeleton:
            for edge in self.skeleton[node]:
                if node == finding:
                    if edge[0] not in out:
                        out.add(edge[0])
                else:
                    if edge[0] == finding and node not in out:
                        out.add(node)
        return out

    def getConnected(self, node):
        return self.skeleton[node]

    def setup(self):
        for node in self.graph:
            self.skeleton[node] = []
            for edge in self.graph[node]:
                self.edges.append([node, edge[0], edge[1]])
        self.edges = sorted(self.edges, key=lambda x: x[2])
