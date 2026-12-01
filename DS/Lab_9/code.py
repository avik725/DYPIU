INF = float('inf')
n = 0
graph = []
def create_graph():
    global n, graph
    n = int(input("Enter number of vertices: "))
    graph = [[INF for j in range(n)] for i in range(n)]
    for i in range(n):
        graph[i][i] = 0
    e = int(input("Enter number of edges: "))
    print("Enter edge details (source destination weight)")
    print("Vertices should be numbered from 0 to", n - 1)
    for i in range(e):
        u, v, w = map(int, input("Enter edge: ").split())
        if 0 <= u < n and 0 <= v < n and w >= 0:
            graph[u][v] = w
            graph[v][u] = w
        else:
            print("Invalid edge or negative weight!")
    print("Weighted graph created successfully.")
def display_graph():
    if n == 0:
        print("Create the graph first.")
        return
    print("\nWeighted Adjacency Matrix:")
    for row in graph:
        for value in row:
            if value == INF:
                print("INF", end="\t")
            else:
                print(value, end="\t")
        print()
def dijkstra(source):
    if source < 0 or source >= n:
        print("Invalid source vertex.")
        return
    distance = [INF] * n
    visited = [False] * n
    parent = [-1] * n
    distance[source] = 0
    for i in range(n):
        # Find the unvisited vertex with minimum distance
        min_distance = INF
        current = -1
        for j in range(n):
            if not visited[j] and distance[j] < min_distance:
                min_distance = distance[j]
                current = j
        # Stop if remaining vertices are unreachable
        if current == -1:
            break
        visited[current] = True
        # Update distances of adjacent vertices
        for neighbor in range(n):
            if (not visited[neighbor]
                    and graph[current][neighbor] != INF):
                new_distance = (
                    distance[current] + graph[current][neighbor]
                )
                if new_distance < distance[neighbor]:
                    distance[neighbor] = new_distance
                    parent[neighbor] = current
    print("\nShortest Paths from Source Vertex:", source)
    print("--------------------------------------")
    for vertex in range(n):
        if distance[vertex] == INF:
            print("Vertex", vertex, ": Not reachable")
        else:
            path = []
            temp = vertex
            while temp != -1:
                path.append(temp)
                temp = parent[temp]
            path.reverse()
            print("Vertex:", vertex)
            print("Shortest Distance:", distance[vertex])
            print("Shortest Path:", " -> ".join(map(str, path)))
            print("--------------------------------------")
# Main Menu
while True:
    print("\n--- DIJKSTRA'S ALGORITHM ---")
    print("1. Create Weighted Graph")
    print("2. Display Adjacency Matrix")
    print("3. Find Shortest Paths")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        create_graph()
    elif choice == 2:
        display_graph()
    elif choice == 3:
        if n == 0:
            print("Create the graph first.")
        else:
            source = int(input("Enter source vertex: "))
            dijkstra(source)
    elif choice == 4:
        print("Program terminated.")
        break
    else:
        print("Invalid choice!")
