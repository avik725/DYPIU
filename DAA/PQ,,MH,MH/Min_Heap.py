import heapq

heap = []

heapq.heappush(heap, 5)
heapq.heappush(heap, 3)
heapq.heappush(heap, 8)
heapq.heappush(heap, 1)
heapq.heappush(heap, 2)

print("Min Heap:", heap)

print("Elements:")
while heap:
    print(heapq.heappop(heap), end=" ")
