import heapq

pq = []

heapq.heappush(pq, (2, "Task B"))
heapq.heappush(pq, (1, "Task A"))
heapq.heappush(pq, (3, "Task C"))

print("Priority Queue:")

while pq:
    priority, task = heapq.heappop(pq)
    print(priority, task)
