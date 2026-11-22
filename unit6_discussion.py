"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

Author: Roman Dilone
Course: CMSC 315 - Data Structures and Analysis
Assignment: Unit 6 Discussion - Hash Tables
Date: November 19, 2026

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""



class CollisionKey:
    """Force distinct demonstration keys to share a hash, not an identity."""

    def __init__(self, sku):
        self.sku = sku

    def __hash__(self):
        # Intentionally poor hashing makes collisions reproducible.
        # Production code should not use this constant hash function.
        return 1

    def __eq__(self, other):
        # Equal hashes alone never establish that two SKUs are equal.
        if not isinstance(other, CollisionKey):
            return NotImplemented
        return self.sku == other.sku


def demonstrate_collisions():
    """Show correctness under collisions while Python handles resolution."""
    print("\n=== CONTROLLED COLLISION DEMONSTRATION ===")
    first = CollisionKey("P100")
    second = CollisionKey("P200")
    assert hash(first) == hash(second) and first != second
    table = {first: 15, second: 9}
    assert len(table) == 2
    assert table[CollisionKey("P100")] == 15
    assert table[CollisionKey("P200")] == 9
    print("P100 and P200 shared a hash but remained separate records.")
    # An equal key updates its record even when another key collides.
    table[CollisionKey("P100")] = 20
    assert len(table) == 2 and table[first] == 20 and table[second] == 9
    print("Updating P100 preserved P200 and kept two distinct keys.")
    print("Python handled collision resolution internally.")
    print("CPython dictionaries use open addressing and probe other slots.")
    print("More collisions mean more probing and equality checks.")
    print("Heavy collisions can degrade operations toward O(n).")
    print("Separate chaining instead groups colliding entries in buckets.")
    print("Load factor measures entries relative to table capacity.")
    print("Resizing helps control occupancy but cannot fix identical hashes.")


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.


    print("\n=== INSERT OPERATIONS ===")
    # A dictionary hashes each SKU to locate its associated stock quantity.
    # Average key operations are O(1); collisions can require extra probes.
    inventory = {}
    for sku, quantity in (("P100", 15), ("P200", 9), ("P300", 0),
                          ("P400", 12), ("P500", 7)):
        inventory[sku] = quantity
        print(f"Added {sku}: quantity {quantity}")
    print("Inventory:", inventory)
    assert len(inventory) == 5

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    # Hashing narrows the search; equality identifies the matching key.
    for sku, expected in (("P100", 15), ("P300", 0)):
        quantity = inventory[sku]
        print(f"Lookup {sku}: {quantity}")
        assert quantity == expected
    print("P300 exists with zero stock; zero does not mean a missing SKU.")

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("Before update:", inventory)
    original_size = len(inventory)
    # Reassigning an equal key replaces its value, not its identity.
    inventory["P100"] = 20
    print("After updating P100 to 20:", inventory)
    print("Distinct SKU count remained:", len(inventory))
    assert inventory["P100"] == 20 and len(inventory) == original_size

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("Before deletion:", inventory)
    # pop removes both the key and its quantity and returns that quantity.
    removed = inventory.pop("P200")
    print(f"Removed P200 with quantity {removed}")
    print("After deletion:", inventory)
    assert removed == 9 and "P200" not in inventory
    assert len(inventory) == 4

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")
    # A unique sentinel distinguishes absent entries from any stored value.
    missing = object()
    assert inventory.get("P999", missing) is missing
    print("Missing lookup P999: no record found; get avoided KeyError.")

    before = inventory.copy()
    assert inventory.pop("P999", missing) is missing
    assert inventory == before
    print("Missing deletion P999: safely left inventory unchanged.")

    # Assignment inserts a new record when the key is not already present.
    inventory["P600"] = 3
    assert inventory["P600"] == 3 and len(inventory) == 5
    print("Assigning missing P600 inserted a new record with quantity 3.")

    empty = {}
    assert empty.get("P100", missing) is missing and len(empty) == 0
    print("Empty inventory: size 0; lookup safely reported no record.")

    # Keys must be hashable; a mutable list cannot serve as a dict key.
    try:
        inventory[["P700"]] = 4
    except TypeError:
        print("Invalid list key: TypeError caught; use an immutable SKU string.")
    else:
        raise AssertionError("A list key should be rejected")

    demonstrate_collisions()
    print("\nAll demonstration assertions passed.")



if __name__ == "__main__":
    main()