
def linear_search(array, target):
    for index, element in enumerate(array):
        if element == target:
            return index
    return -1


array_1 = [10, 20, 30, 40, 50]
search_element = int(input("Enter the element to search for: "))

position = linear_search(array_1, search_element)

if position != -1:
    print(f"Element {search_element} found at index {position}.")
else:
    print(f"Element {search_element} not found in the array.")
