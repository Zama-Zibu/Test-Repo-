#arranging and finding 

def merge_sort_strings_length_desc(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort_strings_length_desc(arr[:mid])
    right = merge_sort_strings_length_desc(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    # Merge by comparing string lengths in descending order
    while i < len(left) and j < len(right):
        if len(left[i]) >= len(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Test the modified merge_sort with 3 string lists

list1 = ["apple", "banana", "mango", "grapes", "pawpaw", "tomatoes", "strawberry", "kiwi", "orange"]
list2 = ["elephant", "dog", "cat", "hippopo", "snake", "panda", "mouse", "rabbit", "giraffe", "lion"]
list3 = ["basketball", "football", "tennis", "soccar", "squash", "netball", "hockey", "cricket", "rugby", "golf"]

sorted_list1 = merge_sort_strings_length_desc(list1)
sorted_list2 = merge_sort_strings_length_desc(list2)
sorted_list3 = merge_sort_strings_length_desc(list3)

print("Sorted list1 by string length (desc):", sorted_list1)
print("Sorted list2 by string length (desc):", sorted_list2)
print("Sorted list3 by string length (desc):", sorted_list3)

# Given list
lst = [27, -3, 4, 5, 35, 2, 1, -40, 7, 18, 9, -1, 16, 100]

# Finding 9 
def linear_search(arr, target):
    for i, num in enumerate(arr):
        if num == target:
            return i
    return -1

index_linear = linear_search(lst, 9)
print(f"\nLinear Search: Number 9 found at index {index_linear} in the unsorted list.")

# 3: Implement Insertion Sort on this list
def insertion_sort(arr):
    sorted_arr = arr[:]  # To avoid mutating original list
    for i in range(1, len(sorted_arr)):
        key = sorted_arr[i]
        j = i - 1

        # Move elements of sorted_arr[0..i-1], that are greater than key,
        while j >= 0 and sorted_arr[j] > key: #basic numeric memory-efficient manner
            sorted_arr[j + 1] = sorted_arr[j]
            j -= 1
        sorted_arr[j + 1] = key
    return sorted_arr

sorted_lst = insertion_sort(lst)
print("Sorted list using Insertion Sort:", sorted_lst)

    #Binary Search on sorted list
def binary_search(arr, target):
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

index_binary = binary_search(sorted_lst, 9)
print(f"Binary Search: Number 9 found at index {index_binary} in the sorted list.")