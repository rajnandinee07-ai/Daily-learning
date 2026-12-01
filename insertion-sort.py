
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return  arr                                                                 

array_1 = [12, 11, 13, 5, 6]
sorted_array = insertion_sort(array_1)
print("Sorted array is:", sorted_array)