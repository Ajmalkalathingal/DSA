class Graph:
    def __init__(self, edges):
        self.edges = edges
        self.graph_dict = {}
        for start, end in edges:
            if start in self.graph_dict:
                self.graph_dict[start].append(end)
            else:
                self.graph_dict[start] = [end]
        print("Graph Dict:", self.graph_dict)

    def get_paths(self, start, end, path=[]):
        path = path + [start]

        print(path,'path')
        if start == end:
            print('hello')
            return [path]

        if start not in self.graph_dict:
            return []

        paths = []
        i = 0 
        print('www')
        for node in self.graph_dict[start]:
            print('after www')
            print(start)
            if node not in path:
                # print(i,'inside',node)
                new_paths = self.get_paths(node, end, path)
                print(new_paths, 'new path')
                i+=1
                # print(i,'after',node, new_paths)
                for p in new_paths:
                    paths.append(p)
                print(paths, ' paths')  
        print(i, 'after backtrack')              
        return paths
    # Graph Dict: {'Mumbai': ['Paris', 'Dubai'], 'Paris': ['Dubai', 'New York'], 'Dubai': ['New York'], 'New York': ['Toronto']}

    def get_shortest_path(self, start, end, path=[]):
        path = path + [start]

        if start == end:
            return path

        if start not in self.graph_dict:
            return None

        shortest_path = None
        for node in self.graph_dict[start]:
            if node not in path:
                sp = self.get_shortest_path(node, end, path)
                if sp:
                    if shortest_path is None or len(sp) < len(shortest_path):
                        shortest_path = sp

        return shortest_path

if __name__ == '__main__':

    # routes = [
    #     ("Mumbai","Pune"),
    #     ("Mumbai", "Surat"),
    #     ("Surat", "Bangaluru"),
    #     ("Pune","Hyderabad"),
    #     ("Pune","Mysuru"),
    #     ("Hyderabad","Bangaluru"),
    #     ("Hyderabad", "Chennai"),
    #     ("Mysuru", "Bangaluru"),
    #     ("Chennai", "Bangaluru")
    # ]

    routes = [
        ("Mumbai", "Paris"),
        ("Mumbai", "Dubai"),
        ("Paris", "Dubai"),
        ("Paris", "New York"),
        ("Dubai", "New York"),
        ("New York", "Toronto"),
    ]

    route_graph = Graph(routes)

    start = "Mumbai"
    end = "New York"

    print(f"All paths between: {start} and {end}: ",route_graph.get_paths(start,end))
    # print(f"Shortest path between {start} and {end}: ", route_graph.get_shortest_path(start,end))

    # start = "Dubai"
    # end = "New York"

    # print(f"All paths between: {start} and {end}: ",route_graph.get_paths(start,end))
    # print(f"Shortest path between {start} and {end}: ", route_graph.get_shortest_path(start,end))


# def feb(n):
#     if n == 1:
#         return 1
#     if n == 0:
#         return 0
#     res1 = feb(n-1)
#     print(res1, 'res1')
#     res2 = feb(n-2)
#     print(res2 , 'res2')

#     return res1 + res2 
# print(feb(3))