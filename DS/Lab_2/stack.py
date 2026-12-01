# Stack Implementation using Array (Python List)
MAX = 5
stack = [None] * MAX
top = -1
# Function for PUSH operation
def push(stack, top, max_size, item):
    if top == max_size - 1:
        print("Stack Overflow")
    else:
        top = top + 1
        stack[top] = item
        print("Element inserted successfully")
    return top

# Function for POP operation
def pop(stack, top):
    if top == -1:
        print("Stack Underflow")
    else:
        item = stack[top]
        stack[top] = None
        top = top - 1
        print("Deleted element:", item)
    return top

# Function for PEEK operation
def peek(stack, top):
    if top == -1:
        print("Stack is empty")
    else:
        print("Top element:", stack[top])

# Function for DISPLAY operation
def display(stack, top):
    if top == -1:
        print("Stack is empty")
    else:
        print("Stack elements:")
        i = top
        while i >= 0:
            print(stack[i])
            i = i - 1

# Main program
while True:
    print("\n----- STACK MENU -----")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            item = int(input("Enter element to insert: "))
            top = push(stack, top, MAX, item)
        case 2:
            top = pop(stack, top)
        case 3:
            peek(stack, top)
        case 4:
            display(stack, top)
        case 5:
            print("Program terminated.")
            break
        case _:
            print("Invalid choice! Please try again.")

