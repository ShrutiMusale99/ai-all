# Greedy Approach using Selection Sort

def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        # Assume current index has minimum element
        min_index = i

        # Find the minimum element in remaining unsorted array
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the found minimum element with first unsorted element
        arr[i], arr[min_index] = arr[min_index], arr[i]

        print(f"Pass {i + 1}: {arr}")

# Driver code
numbers = [64, 25, 12, 22, 11]

print("Original Array:")
print(numbers)

selection_sort(numbers)

print("\nSorted Array:")
print(numbers)