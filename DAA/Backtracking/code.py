# Write a program to perform binary search technique on the following data
#       B I N A R Y
# Search the key "A" from it. Print the number of iterations and show in
# how many iterations the key can be found

def binary_search(arr, key):
    n = len(arr)
    start = 0
    end =  n - 1
    i = 1

    while(start < end):
        # print("Number of Iteration: ", i)
        mid = (start + end) // 2
        i = i + 1
        if arr[mid] == key:
            break

        if arr[mid] > key:
            end = mid - 1

        if arr[mid] < key:
            start = mid + 1

    print("Number of Iteration Required : ", i)
    return mid



arr = ["B","I","N","A","R","Y"]
arr.sort()
print("Arrey after sortin :", arr)
print("Index of key :",binary_search(arr, "A"))