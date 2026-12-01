arr = [10, 20, 30, 40, 50]

print("Array:", arr)
print("1. Linear Search")
print("2. Binary Search")

choice = int(input("Enter your choice: "))
key = int(input("Enter element to search: "))

if choice == 1:
    # Linear Search
    found = False

    for i in range(len(arr)):
        if arr[i] == key:
            print("Element found at index", i)
            found = True
            break

    if not found:
        print("Element not found")

elif choice == 2:
    # Binary Search
    low = 0
    high = len(arr) - 1
    found = False

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            print("Element found at index", mid)
            found = True
            break
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    if not found:
        print("Element not found")

else:
    print("Invalid choice")
