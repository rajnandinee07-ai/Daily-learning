def binary_search(array, target):
    left, right = 0, len(array) - 1

    while left <= right:
        mid = (left + right) // 2

        if array[mid] == target:
            return mid
        elif array[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
array_1 = [10, 20, 30, 40]
search_element = int(input("Enter the element to search for: "))

position = binary_search(array_1, search_element)

if position != -1:
    print(f"Element {search_element} found at index {position}.")
else:
    print(f"Element {search_element} not found in the array.")