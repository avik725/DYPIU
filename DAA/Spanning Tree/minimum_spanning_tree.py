# Minimum Spanning Tree using Kruskal's Algorithm

def kruskal(edges, n):
    parent = list(range(1, n + 1))
    edges.sort()
    cost = 0
    count = 0

    for w, u, v in edges:
        a, b = u, v
        while parent[a] != a:
            a = parent[a]
        while parent[b] != b:
            b = parent[b]

        if a != b:
            parent[a] = b
            cost += w
            count += 1
            print(u, "-", v, ":", w)

        if count == n-1 :
            break

    if count < n - 1:
        print("Graph is disconnected. no complete MST")

    print("Total Cost : ", cost)

# each edge is weight, u, v
edges = [
    (10, 1, 6),
    (28, 1, 2),
    (16, 2, 3),
    (14, 2, 7),
    (12, 3, 4),
    (18, 4, 7),
    (22, 4, 5),
    (24, 5, 7), 
    (25, 5, 6)
]

kruskal(edges, 7)