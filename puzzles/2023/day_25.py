import networkx as nx


def part_one(data):
    g = nx.Graph()
    for line in data:
        L, R = line.split(":")
        for node in R.strip().split():
            g.add_edge(L, node)
            g.add_edge(node, L)
    g.remove_edges_from(nx.minimum_edge_cut(g))
    a, b = nx.connected_components(g)
    return (len(a) * len(b))


def part_two(data):
    return 0
