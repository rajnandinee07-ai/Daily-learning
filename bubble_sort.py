def bubble_sort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n-i-1):
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
    return array

array_1 = [64, 34, 25, 12, 22, 11, 90]
sorted = bubble_sort(array_1)
print("Sorted array is:", sorted)
