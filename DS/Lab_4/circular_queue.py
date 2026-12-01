# Circular Queue Using Array
MAX = 5
queue = [None] * MAX
front = -1
rear = -1

# Enqueue operation
def enqueue(value):
    global front, rear
    # Check queue overflow
    if (rear + 1) % MAX == front:
        print("Queue Overflow")
        return
    # Insert the first element
    if front == -1:
        front = 0
        rear = 0
    else:
        rear = (rear + 1) % MAX
    queue[rear] = value
    print(value, "inserted into the queue.")
# Dequeue operation
def dequeue():
    global front, rear
    # Check queue underflow
    if front == -1:
        print("Queue Underflow")
        return
    value = queue[front]
    print(value, "deleted from the queue.")
    # If only one element exists
    if front == rear:
        front = -1
        rear = -1
    else:
        front = (front + 1) % MAX

# Peek operation
def peek():
    if front == -1:
        print("Queue is Empty")
    else:
        print("Front element:", queue[front])

# Display operation
def display():
    if front == -1:
        print("Queue is Empty")
        return
    print("Queue elements:", end=" ")
    i = front
    while True:
        print(queue[i], end=" ")
        if i == rear:
            break
        i = (i + 1) % MAX
    print()

# Menu-driven program
while True:
    print("\n--- CIRCULAR QUEUE MENU ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        value = int(input("Enter value to insert: "))
        enqueue(value)
    elif choice == "2":
        dequeue()
    elif choice == "3":
        peek()
    elif choice == "4":
        display()
    elif choice == "5":
        print("Program terminated.")
        break
    else:
        print("Invalid choice. Please try again.")
