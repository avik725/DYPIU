# Singly Linked List Operations
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Insert at Beginning
def insert_at_beginning(head, value):
    # Create a new node
    new = Node(value)
    # NEW.next = HEAD
    new.next = head
    # HEAD = NEW
    head = new
    return head

# Insert at End
def insert_at_end(head, value):
    # Create a new node
    new = Node(value)
    # NEW.next = None
    new.next = None
    # If HEAD == None
    if head is None:
        head = new
        return head

    # TEMP = HEAD
    temp = head
    # Traverse to the last node
    while temp.next is not None:
        temp = temp.next
    # TEMP.next = NEW
    temp.next = new
    return head

# Insert at Position
def insert_at_position(head, value, pos):
    # Create a new node
    new = Node(value)
    # If position is 1
    if pos == 1:
        new.next = head
        head = new
        return head
    # TEMP = HEAD
    temp = head

    # Traverse to position (pos - 1)
    for i in range(pos - 2):
        if temp is None:
            print("Invalid position.")
            return head
        temp = temp.next
    # Check for invalid position
    if temp is None:
        print("Invalid position.")
        return head

    # NEW.next = TEMP.next
    new.next = temp.next

    # TEMP.next = NEW
    temp.next = new
    return head

# Delete from Beginning
def delete_from_beginning(head):
    # If HEAD == None
    if head is None:
        print("List is empty.")
        return head

    # TEMP = HEAD
    temp = head
    # HEAD = HEAD.next
    head = head.next

    # Remove reference to the deleted node
    temp.next = None
    return head

# Delete from End
def delete_from_end(head):
    # If HEAD == None
    if head is None:
        print("List is empty.")
        return head

    # If only one node exists
    if head.next is None:
        head = None
        return head

    # TEMP = HEAD
    temp = head

    # Traverse until second-last node
    while temp.next.next is not None:
        temp = temp.next

    # TEMP.next = None
    temp.next = None
    return head

# Delete at Position
def delete_at_position(head, pos):
    # If HEAD == None
    if head is None:
        print("List is empty.")
        return head

    # If position is 1
    if pos == 1:
        head = head.next
        return head

    # TEMP = HEAD
    temp = head

    # Traverse to position (pos - 1)
    for i in range(pos - 2):
        if temp is None or temp.next is None:
            print("Invalid position.")
            return head

        temp = temp.next

    # Check whether the position exists
    if temp is None or temp.next is None:
        print("Invalid position.")
        return head

    # TEMP.next = TEMP.next.next
    temp.next = temp.next.next
    return head

# Traverse Linked List
def traverse(head):
    if head is None:
        print("List is empty.")
        return

    temp = head

    while temp is not None:
        print(temp.data, end="")

        if temp.next is not None:
            print(" -> ", end="")

        temp = temp.next

    print(" -> None")

# Main Program
head = None
while True:
    print("\n----- Singly Linked List -----")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Position")
    print("4. Delete from Beginning")
    print("5. Delete from End")
    print("6. Delete at Position")
    print("7. Traverse")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        head = insert_at_beginning(head, value)
        print("Node inserted successfully.")

    elif choice == 2:
        value = int(input("Enter value: "))
        head = insert_at_end(head, value)
        print("Node inserted successfully.")

    elif choice == 3:
        value = int(input("Enter value: "))
        pos = int(input("Enter position: "))

        head = insert_at_position(head, value, pos)
        print("Node inserted successfully.")

    elif choice == 4:
        head = delete_from_beginning(head)
        print("Node deleted successfully.")

    elif choice == 5:
        head = delete_from_end(head)
        print("Node deleted successfully.")

    elif choice == 6:
        pos = int(input("Enter position: "))

        head = delete_at_position(head, pos)
        print("Node deleted successfully.")

    elif choice == 7:
        traverse(head)

    elif choice == 8:
        print("Program terminated.")
        break

    else:
        print("Invalid choice. Please try again.")
