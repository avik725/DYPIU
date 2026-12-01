arr = [10, 20, 30, 40, 50]
while True:
    print("\n===== ARRAY OPERATIONS =====")
    print("1. Traversal")
    print("2. Insertion")
    print("3. Deletion")
    print("4. Display")
    print("5. Exit")
    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            # Traversal
            print("Array elements:")

            for i in range(len(arr)):
                print(arr[i], end=" ")
            print()

        case 2:
            # Insertion
            element = int(input("Enter element to insert: "))
            position = int(input("Enter position: "))
            if position < 0 or position > len(arr):
                print("Invalid position")
            else:
                # Add extra space
                arr.append(0)
                # Shift elements to the right
                for i in range(len(arr) - 1, position, -1):
                    arr[i] = arr[i - 1]
                # Insert new element
                arr[position] = element

                print("Element inserted successfully.")
        case 3:
            # Deletion
            position = int(input("Enter position to delete: "))
            if position < 0 or position >= len(arr):
                print("Invalid position")
            else:
                # Shift elements to the left
                for i in range(position, len(arr) - 1):
                    arr[i] = arr[i + 1]
                # Remove the last element manually
                arr = arr[:len(arr) - 1]
                print("Element deleted successfully.")
        case 4:
            # Display
            print("Array:", arr)
        case 5:
            print("Program terminated.")
            break
        case _:
            print("Invalid choice.")
