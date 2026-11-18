
"""
=====================================================
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)
=====================================================

INSTRUCTIONS:
In this assignment, you will implement and analyze two
fundamental search algorithms: linear search and binary search.

You will demonstrate your understanding by modifying the
provided code, running experiments on different dataset sizes,
and clearly explaining your results through code comments
and program output.
"""

import time


def linear_search(lst, target):
    """
    TODO (Student):
    Implement a linear search algorithm.

    Requirements:
    - Search the list from beginning to end.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining why linear search
      has O(n) time complexity.
    """

    # Linear search checks each element individually.
    # In the worst case, it checks all n elements,
    # resulting in O(n) time complexity.
    for index in range(len(lst)):
        if lst[index] == target:
            return index

    return -1


def binary_search(lst, target):
    """
    TODO (Student):
    Implement a binary search algorithm.

    Requirements:
    - Assume the list is already sorted.
    - Repeatedly reduce the search space by half.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining how each iteration
      reduces the search space.
    """

    left = 0
    right = len(lst) - 1

    while left <= right:
        mid = (left + right) // 2

        if lst[mid] == target:
            return mid

        # Eliminate the left half when the target
        # is greater than the middle value.
        elif lst[mid] < target:
            left = mid + 1

        # Otherwise, eliminate the right half.
        else:
            right = mid - 1

        # Each iteration cuts the search space in half,
        # resulting in O(log n) time complexity.

    return -1


def main():
    print("=== UNIT 5: SEARCH ALGORITHMS ===")
    print("Military Personnel ID Lookup System")

    # ===============================
    # TODO (Student): SMALL DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a small sorted dataset.
    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    #    - a value that does not exist
    # 4. Use comments to clearly explain the results.

    print("\n=== SMALL DATASET TEST ===")

    # Create a sorted list of fictional Soldier IDs.
    small_dataset = [
        1001, 1002, 1003, 1004, 1005,
        1006, 1007, 1008, 1009, 1010
    ]

    print("Personnel IDs:", small_dataset)

    # Both algorithms should return index 6 for ID 1007.
    target = 1007

    print("Searching for:", target)
    print("Linear search index:",
          linear_search(small_dataset, target))
    print("Binary search index:",
          binary_search(small_dataset, target))

    # Both algorithms return -1 because ID 1050
    # does not exist in the dataset.
    target = 1050

    print("\nSearching for:", target)
    print("Linear search index:",
          linear_search(small_dataset, target))
    print("Binary search index:",
          binary_search(small_dataset, target))

    # ===============================
    # TODO (Student): LARGE DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a much larger sorted dataset.
    # 2. Test both search algorithms.
    # 3. Compare the results.
    # 4. Use comments to explain why binary search becomes more
    #    efficient as datasets grow larger.

    print("\n=== LARGE DATASET TEST ===")

    # Generate 100,000 fictional personnel IDs.
    large_dataset = list(range(100000, 200000))
    target = 199999

    print("Dataset size:", len(large_dataset))
    print("Searching for:", target)

    # Measure linear search execution time.
    start = time.perf_counter()
    linear_result = linear_search(large_dataset, target)
    linear_time = time.perf_counter() - start

    # Measure binary search execution time.
    start = time.perf_counter()
    binary_result = binary_search(large_dataset, target)
    binary_time = time.perf_counter() - start

    print("Linear search index:", linear_result)
    print(f"Linear search time: {linear_time:.9f} seconds")

    print("Binary search index:", binary_result)
    print(f"Binary search time: {binary_time:.9f} seconds")

    # Both algorithms return the same index.
    # Linear search checks 100,000 elements in this case.
    # Binary search requires at most 17 comparisons.
    # This makes binary search more efficient for
    # large sorted datasets.

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Single-element list
    # - Value not present
    # - Value at the first position
    # - Value at the last position
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Empty list: both searches return -1.
    print("\nEmpty list:")
    print("Linear:", linear_search([], 1001))
    print("Binary:", binary_search([], 1001))

    # Single-element list: both return index 0.
    print("\nSingle-element list:")
    print("Linear:", linear_search([1001], 1001))
    print("Binary:", binary_search([1001], 1001))

    # Missing value: both return -1.
    print("\nMissing personnel ID:")
    print("Linear:", linear_search(small_dataset, 9999))
    print("Binary:", binary_search(small_dataset, 9999))

    # First position: both return index 0.
    print("\nFirst position:")
    print("Linear:", linear_search(small_dataset, 1001))
    print("Binary:", binary_search(small_dataset, 1001))

    # Last position: both return index 9.
    print("\nLast position:")
    print("Linear:", linear_search(small_dataset, 1010))
    print("Binary:", binary_search(small_dataset, 1010))


if __name__ == "__main__":
    main()
