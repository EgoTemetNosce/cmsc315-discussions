"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

from random import Random
from statistics import median
from time import perf_counter


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Copy the list to preserve the original input.
    result = list(lst)

    # Each pass moves the largest remaining value to the end.
    for end in range(len(result) - 1, 0, -1):
        swapped = False

        # Compare neighboring values in the unsorted portion.
        for index in range(end):
            if result[index] > result[index + 1]:
                # Swap the neighboring values.
                result[index], result[index + 1] = (
                    result[index + 1],
                    result[index],
                )
                swapped = True

        # Stop early when a complete pass requires no swaps.
        if not swapped:
            break

    # Equal values are never swapped, preserving stability.
    return result


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Empty and single-element lists are already sorted.
    if len(lst) <= 1:
        return list(lst)

    # Divide the list into two smaller halves.
    midpoint = len(lst) // 2

    # Recursively sort each half.
    left = merge_sort(lst[:midpoint])
    right = merge_sort(lst[midpoint:])

    # Combine the sorted halves into a new list.
    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    left_index = 0
    right_index = 0

    # Compare the next available value from each sorted half.
    while left_index < len(left) and right_index < len(right):
        # Choose the left value on ties to preserve stability.
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    # Append values remaining after one half is exhausted.
    result.extend(left[left_index:])
    result.extend(right[right_index:])

    return result


def check_dataset(label, values):
    """Display results and verify sorting without changing the input."""
    original = values.copy()
    expected = sorted(values)

    bubble_result = bubble_sort(values)
    merge_result = merge_sort(values)

    # Compare both algorithms against a trusted reference result.
    assert bubble_result == expected
    assert merge_result == expected

    # Confirm neither sorting function changed the original list.
    assert values == original

    print(f"\n{label}")
    print("Original:", values)
    print("Bubble Sort:", bubble_result)
    print("Merge Sort:", merge_result)
    print("Checks passed.")


class Content:
    """Compare rating keys without using titles to break ties."""

    def __init__(self, title, rating):
        self.title = title
        self.rating = rating

    def __gt__(self, other):
        # Higher ratings come first in the recommendation list.
        return self.rating < other.rating

    def __le__(self, other):
        # Equal ratings remain in their original relative order.
        return self.rating >= other.rating


def streaming_example():
    """Verify that equal-rated recommendations retain their order."""
    print("\n=== STREAMING RECOMMENDATIONS ===")

    content = [
        Content("Premiere A", 5),
        Content("Comedy", 3),
        Content("Premiere B", 5),
        Content("Documentary", 4),
    ]

    original_titles = [item.title for item in content]
    expected_titles = [
        "Premiere A",
        "Premiere B",
        "Documentary",
        "Comedy",
    ]

    for algorithm in (bubble_sort, merge_sort):
        recommendations = algorithm(content)

        # Checking titles verifies stability for the two rating-5 items.
        assert [item.title for item in recommendations] == expected_titles
        assert [item.title for item in content] == original_titles

        print(f"\n{algorithm.__name__}:")
        for item in recommendations:
            print(f"{item.title}: rating {item.rating}")

    print("\nStability checks passed.")


def benchmark():
    """Compare median sorting times across sizes and input orderings."""
    print("\n=== PERFORMANCE COMPARISON ===")
    print("Median of 3 runs, measured in milliseconds.")
    print("Times vary between computers and runs.")

    # A fixed seed makes the random datasets reproducible.
    random = Random(7)

    for size in (100, 500, 1000):
        datasets = {
            "Random": [random.randrange(10000) for _ in range(size)],
            "Sorted": list(range(size)),
            "Reverse": list(range(size - 1, -1, -1)),
        }

        for label, values in datasets.items():
            expected = sorted(values)
            original = values.copy()
            times = []

            for algorithm in (bubble_sort, merge_sort):
                measurements = []

                for _ in range(3):
                    start = perf_counter()
                    result = algorithm(values)
                    elapsed = (perf_counter() - start) * 1000

                    # Keep correctness checks outside the timed operation.
                    assert result == expected
                    assert values == original
                    measurements.append(elapsed)

                times.append(median(measurements))

            print(
                f"Size: {size:4} | {label:7} | "
                f"Bubble: {times[0]:9.3f} ms | "
                f"Merge: {times[1]:9.3f} ms"
            )


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")

    check_dataset(
        "Unsorted content ratings",
        [84, 19, 72, 55, 91, 38, 66, 55],
    )

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")

    check_dataset(
        "Partially sorted content ratings",
        [10, 20, 30, 50, 40, 60, 80, 70],
    )

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    edge_cases = [
        ("Empty list: returns an empty list", []),
        ("Single item: no rearrangement needed", [42]),
        ("Already sorted: Bubble Sort stops early", [1, 2, 3, 4]),
        ("Reverse sorted: requires rearrangement", [4, 3, 2, 1]),
        ("Duplicates: all occurrences are retained", [3, 1, 3, 1]),
        ("Negative values and zero: numeric ordering", [0, -2, 4, -2]),
    ]

    for label, values in edge_cases:
        check_dataset(label, values)

    # Demonstrate stable sorting in a real-world recommendation example.
    streaming_example()

    # Compare performance using multiple sizes and orderings.
    benchmark()

    print("\nAll sorting, input-preservation, and stability checks passed.")


if __name__ == "__main__":
    main()
