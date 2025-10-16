'''
Writing a linear search algorithm in Python and testing it with a simple example and with explanation Also writing a details notes when to use linear search and how it works
'''     
def linear_search(arr, target):
    for index, value in enumerate(arr):
        if value == target:
            return index    # Return the index of the target if found
    return -1  # Return -1 if the target is not found

# Example usage of linear search
arr = [10, 20, 30, 40, 50]
target = 80 # Element to search for
result = linear_search(arr, target)
if result != -1:
    print(f"Element found at index: {result}")
else:
    print("Element not found")

'''
Linear search is a simple search algorithm that checks each element in a list or array sequentially until it finds the target element or reaches the end of the list.
It is best used for small datasets or when the data is unsorted, as it does not require any specific order of elements.
'''