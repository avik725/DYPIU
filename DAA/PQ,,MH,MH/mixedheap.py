import heapq

# Priority Queue
def priority_queue():
    pq = []

    heapq.heappush(pq, (2, "Task B"))
    heapq.heappush(pq, (1, "Task A"))
    heapq.heappush(pq, (3, "Task C"))

    print("Priority Queue:")

    while pq:
        priority, task = heapq.heappop(pq)
        print(priority, task)


# Min Heap
def min_heap():
    heap = []

    for x in [5, 3, 8, 1, 2]:
        heapq.heappush(heap, x)

    print("Min Heap:", heap)

    print("Elements:")
    while heap:
        print(heapq.heappop(heap), end=" ")


# Max Heap
def max_heap():
    heap = []

    for x in [5, 3, 8, 1, 2]:
        heapq.heappush(heap, -x)

    print("\nMax Heap:")

    while heap:
        print(-heapq.heappop(heap), end=" ")


# Main Program
print("1. Priority Queue")
print("2. Min Heap")
print("3. Max Heap")

choice = int(input("Enter your choice: "))

if choice == 1:
    priority_queue()

elif choice == 2:
    min_heap()

elif choice == 3:
    max_heap()

else:
    print("Invalid choice")
