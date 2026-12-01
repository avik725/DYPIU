# Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = []
    right = []
    for i in range(len(arr) - 1):
        if arr[i] <= pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])
    return quick_sort(left) + [pivot] + quick_sort(right)

# Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result

# Main Program
while True:
    print("\n--- SORTING ALGORITHMS ---")
    print("1. Bubble Sort")
    print("2. Quick Sort")
    print("3. Merge Sort")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 4:
        print("Program terminated.")
        break

    if choice in [1, 2, 3]:
        n = int(input("Enter number of elements: "))
        arr = list(map(int, input("Enter elements: ").split()))
        if len(arr) != n:
            print("Please enter exactly", n, "elements.")
            continue
        if choice == 1:
            print("Sorted Array using Bubble Sort:",
                  bubble_sort(arr.copy()))
        elif choice == 2:
            print("Sorted Array using Quick Sort:",
                  quick_sort(arr.copy()))
        elif choice == 3:
            print("Sorted Array using Merge Sort:",
                  merge_sort(arr.copy()))
    else:
        print("Invalid choice!")
