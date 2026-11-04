"""
==================================================
Unit 3 DISCUSSION: List Operations (Insert, Delete, Search)
==================================================

INSTRUCTIONS:
This assignment focuses on understanding how lists behave when elements
are inserted, removed, and searched. You will analyze how Python lists
shift elements in memory and how different operations impact performance.
"""


def insert_at(lst, index, value):
    """
    TODO (Student):
    Insert a value into the list at the specified index.

    Requirements:
    - Use a list operation to insert the value.
    - Add comments explaining what happens to existing elements
      after an insertion occurs.
    - Use comments to explain how insertion performance may vary depending on
      where the insertion occurs.
    """
    
    # Insert the value at the requested position.
    # Items after this position move one place to the right.
    # Inserting at the end is usually faster because nothing shifts.
    lst.insert(index, value)



def delete_at(lst, index):
    """
    TODO (Student):
    Remove and return the value at the specified index.

    Requirements:
    - Validate that the index exists.
    - Return the removed value.
    - Return None if the index is invalid.
    - Add comments explaining why index validation and safe deletion are important.
    """
    
    # Check that the index is valid before deleting.
    # This prevents an error if the index is outside the list.
    if 0 <= index < len(lst):
        # Remove the item and return its value.
        # Items after it move one position to the left.
        return lst.pop(index)

    # Return None if the index is invalid.
    return None



def search_value(lst, value):
    """
    TODO (Student):
    Search for a value within the list.

    Requirements:
    - Return the index if the value is found.
    - Return -1 if the value is not found.
    - Add comments explaining why this is a linear search and why it scans sequentially.
    """
    
    # Check each item in the list one at a time.
    # This is called a linear search.
    for index in range(len(lst)):
        if lst[index] == value:
            # Return the position when the value is found.
            return index

    # Return -1 if the value is not in the list.
    return -1



def main():
    print("=== UNIT 3: LIST OPERATIONS ===")

    # ===============================
    # TODO (Student): INSERTION TESTS
    # ===============================
    #
    # Requirements:
    # 1. Create a list containing several values.
    # 2. Display the original list.
    # 3. Test insertion at:
    #    - the beginning
    #    - the middle
    #    - the end
    # 4. Display the list after each insertion.
    # 5. Use comments to explain each step in the implementation.

    print("\n=== INSERTION TESTS ===")
    print("TODO: Create a list and demonstrate insertions.")

    # Create a list of fruits.
    fruits = ["Apple", "Banana", "Mango"]
    print("Original list:", fruits)

    # Insert at the beginning.
    insert_at(fruits, 0, "Orange")
    print("After beginning insertion:", fruits)

    # Insert in the middle.
    insert_at(fruits, 2, "Grape")
    print("After middle insertion:", fruits)

    # Insert at the end.
    insert_at(fruits, len(fruits), "Pineapple")
    print("After end insertion:", fruits)

    # ===============================
    # TODO (Student): DELETION TESTS
    # ===============================
    #
    # Requirements:
    # 1. Delete an item from:
    #    - the beginning
    #    - the middle
    #    - the end
    # 2. Display the removed value.
    # 3. Display the updated list after each deletion.
    # 4. Use comments to clearly explain what is happening in the output.

    print("\n=== DELETION TESTS ===")
    print("TODO: Demonstrate deletions from multiple positions.")

    # Create a list to test deletions.
    fruits = ["Apple", "Banana", "Mango", "Orange", "Grape"]
    print("Original list:", fruits)

    # Delete the first item.
    removed = delete_at(fruits, 0)
    print("Removed from beginning:", removed)
    print("Updated list:", fruits)

    # Delete an item from the middle.
    removed = delete_at(fruits, 1)
    print("Removed from middle:", removed)
    print("Updated list:", fruits)

    # Delete the last item.
    removed = delete_at(fruits, len(fruits) - 1)
    print("Removed from end:", removed)
    print("Updated list:", fruits)

    # ===============================
    # TODO (Student): SEARCH TESTS
    # ===============================
    #
    # Requirements:
    # 1. Search for a value that exists.
    # 2. Search for a value that does not exist.
    # 3. Display the search results with clear explanations.
    # 4. Use comments to explain each step.

    print("\n=== SEARCH TESTS ===")
    print("TODO: Demonstrate searching for values.")

    # Create a list to test searching.
    fruits = ["Apple", "Banana", "Mango", "Orange"]
    print("Original list:", fruits)

    # Search for an item that exists.
    result = search_value(fruits, "Mango")
    print("Mango found at index:", result)

    # Search for the first item.
    result = search_value(fruits, "Apple")
    print("Apple found at index:", result)

    # Search for an item that does not exist.
    result = search_value(fruits, "Grape")
    print("Grape search result:", result)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Delete using an invalid index
    # - Search for a missing value
    # - Insert into an empty list
    # - Delete from an empty list
    # - Use comments to explain each edge case.

    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate at least two edge cases.")

    # Test an empty list.
    empty_list = []
    print("Empty list:", empty_list)

    # Search for an item in an empty list.
    print("Search empty list:", search_value(empty_list, "Apple"))

    # Try deleting from an empty list.
    print("Delete empty list:", delete_at(empty_list, 0))

    # Try deleting using an invalid index.
    fruits = ["Apple", "Banana", "Mango"]
    print("Before invalid deletion:", fruits)
    print("Invalid deletion:", delete_at(fruits, 10))
    print("After invalid deletion:", fruits)

    # Insert into an empty list.
    insert_at(empty_list, 0, "Orange")
    print("After inserting into empty list:", empty_list)



if __name__ == "__main__":
    main()