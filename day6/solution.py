import networkx as nx

with open('input.txt') as f:
    data = f.read()

G = nx.Graph()

for line in data.splitlines():
    base, the_rest = line.strip().split('-')
    for other_node in the_rest.split(','):
        G.add_edge(base, other_node)

print(nx.center(G))