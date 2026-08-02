import random
import time

"""
PART 1: SELECTION ALGORITHMS
Selection algorithms are used to find the 'k-th smallest' element in an unsorted list.
For example, in [3, 1, 4, 2], the 2nd smallest element is 2.
"""

def randomized_partition(arr, low, high):
    """
    This helper function picks a random 'pivot' and rearranges the array.
    All elements smaller than the pivot move to its left, and larger ones move to its right.
    """
    # Pick a random index between low and high as our pivot
    pivot_idx = random.randint(low, high)
    
    # Swap the random pivot with the last element so we can work with it easily
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    
    pivot = arr[high]
    i = low - 1  # Pointer for the boundary of elements smaller than the pivot
    
    # Loop through the array and move smaller elements to the left side
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            
    # Finally, move the pivot to its correct sorted position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def randomized_select(arr, low, high, k):
    """
    Randomized Selection (Quickselect).
    Expected Time Complexity: O(n)
    Worst-case Time Complexity: O(n^2)
    
    It works by partitioning the array and only searching the half where k must be.
    """
    # Base case: If the array has only one element, return it
    if low == high:
        return arr[low]
    
    # Partition the array and get the pivot's final position
    q = randomized_partition(arr, low, high)
    
    # Calculate the rank of the pivot (how many elements are to its left + 1)
    i = q - low + 1
    
    if k == i:
        # We found the k-th smallest element!
        return arr[q]
    elif k < i:
        # The k-th smallest element is in the left side
        return randomized_select(arr, low, q - 1, k)
    else:
        # The k-th smallest element is in the right side
        # We subtract 'i' because we've already skipped 'i' elements
        return randomized_select(arr, q + 1, high, k - i)

def get_median(arr):
    """Simple helper to find the median of a small list (up to 5 elements)."""
    arr.sort()
    return arr[len(arr)//2]

def median_of_medians_select(arr, k):
    """
    Deterministic Selection (Median of Medians).
    Worst-case Time Complexity: O(n)
    
    This algorithm ensures a good pivot by finding the median of medians.
    """
    # Base case: If the list is small, just sort and return the k-th element
    if len(arr) <= 5:
        arr.sort()
        return arr[k-1]
    
    # Step 1: Divide the list into groups of 5 and find the median of each group
    medians = []
    for i in range(0, len(arr), 5):
        group = arr[i:i+5]
        medians.append(get_median(group))
    
    # Step 2: Recursively find the median of those medians to use as our pivot
    # This pivot is guaranteed to be 'good' (near the middle of the whole list)
    pivot = median_of_medians_select(medians, (len(medians) + 1) // 2)
    
    # Step 3: Partition the original list into three parts based on the pivot
    low = [x for x in arr if x < pivot]    # Elements smaller than pivot
    high = [x for x in arr if x > pivot]   # Elements larger than pivot
    count = len(arr) - len(low) - len(high) # Elements equal to pivot
    
    # Step 4: Decide which part to search next
    if k <= len(low):
        # Search in the 'low' part
        return median_of_medians_select(low, k)
    elif k <= len(low) + count:
        # The pivot itself is the k-th smallest element
        return pivot
    else:
        # Search in the 'high' part
        return median_of_medians_select(high, k - len(low) - count)

# Testing the implementations
if __name__ == "__main__":
    test_arr = [12, 3, 5, 7, 4, 19, 26, 2, 1, 0, 15]
    k = 4 # We want to find the 4th smallest element
    
    print("--- Selection Algorithms Test ---")
    print(f"Original Array: {test_arr}")
    print(f"Finding the {k}-th smallest element...")
    
    result_rand = randomized_select(test_arr.copy(), 0, len(test_arr)-1, k)
    result_det = median_of_medians_select(test_arr.copy(), k)
    
    print(f"Randomized Select Result: {result_rand}")
    print(f"Deterministic Select Result: {result_det}")
