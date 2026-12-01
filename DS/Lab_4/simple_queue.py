# Queue Implementation Using Array
MAX = 5
queue = [None] * MAX
front = -1
rear = -1
# Enqueue operation
def enqueue(value):
    global front, rear
    if rear == MAX - 1:
        print("Queue Overflow")
        return
    if front == -1:
        front = 0
    rear = rear + 1
    queue[rear] = value
    print(value, "inserted into the queue.")

# Dequeue operation
def dequeue():
    global front, rear
    if front == -1 or front > rear:
        print("Queue Underflow")
        return
    value = queue[front]
    print(value, "deleted from the queue.")
    front = front + 1
    # Reset queue when it becomes empty
    if front > rear:
        front = -1
        rear = -1

# Peek operation
def peek():
    if front == -1 or front > rear:
        print("Queue is Empty")
        return
    print("Front element:", queue[front])

# Display operation
def display():
    if front == -1 or front > rear:
        print("Queue is Empty")
        return
    i = front
    print("Queue elements:", end=" ")
    while i <= rear:
        print(queue[i], end=" ")
        i = i + 1
    print()

# Menu-driven program
while True:
    print("\n--- QUEUE MENU ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        value = int(input("Enter value to insert: "))
        enqueue(value)
    elif choice == 2:
        dequeue()
    elif choice == 3:
        peek()
    elif choice == 4:
        display()
    elif choice == 5:
        print("Program terminated.")
        break
    else:
        print("Invalid choice. Please try again.")

