# Unit 6 Discussion Dictionaries as Hash Tables

Author: Roman Dilone  
Course: CMSC 315 – Data Structures and Analysis  
Date: November 19, 2026

## Overview

I completed the starter using an inventory lookup scenario. I preserved every original TODO prompt and comment, replaced placeholder output with implemented demonstrations, and added explanatory comments and assertions.

## Learning Objectives

I inserted key-value pairs, retrieved quantities, replaced existing values, removed records, and explained hashing and collision handling.

## Requirements and Implementation

1. I created an empty dictionary and added five SKU–quantity pairs.
2. I retrieved P100 and P300, including an existing zero-stock record.
3. I updated P100 from 15 to 20 and verified that the distinct SKU count stayed at five.
4. I deleted P200 and verified that its key disappeared and the count decreased to four.
5. I tested missing lookup, missing deletion, new-key assignment, an empty dictionary, and an invalid unhashable list key.
6. I used warehouse inventory as the real-world scenario throughout the program.

## Execution and Verification

I executed:

```bash
python unit6_discussion.py
```

The program completed with **All demonstration assertions passed.** Assertions checked retrieved quantities, replacement without duplication, deletion, unchanged state after missing deletion, empty data, and colliding keys. The run was performed during preparation; the IntelliJ run and GitHub submission remained student steps.

## Hashing and Collision Analysis

The inventory dictionary associated immutable string SKUs with integer quantities. A hash guided key lookup, while equality distinguished the correct key. Existing-key assignment replaced a value; equal keys did not create duplicate records. A zero quantity represented an existing out-of-stock product rather than an absent key. A unique sentinel made missing operations explicit.

I added a small CollisionKey class that deliberately returned the same hash for distinct SKUs. The demonstration verified that P100 and P200 remained separate, and that updating an equal P100 key did not alter P200. This class was only an educational example; ordinary inventory used string keys. Its identifier was not changed after insertion.

Python handled collision resolution internally. CPython used open addressing, probing other slots when necessary. Separate chaining was an alternative design that stored colliding entries together in buckets. More collisions increased probing and equality checks. With suitable hashing, dictionary key operations took average O(1) time; heavy collisions could degrade operations toward O(n). Insertion was amortized because occasional resizing required more work. Storage grew O(n) with the number of entries, including unused capacity and object overhead.

Load factor described occupancy relative to capacity. Resizing helped avoid excessive occupancy, but it could not make intentionally identical hashes distinct. The demonstration did not measure timing or inspect internal capacity; it verified correctness under forced collisions.

## Discussion Board Reflection

I learned how Python dictionaries connected unique keys with values and supported inventory operations without scanning every product. I stored quantities under SKU strings, retrieved existing records, replaced a quantity, and removed an entry. Updating an existing SKU preserved the number of records, which helped distinguish product types from total units in stock.

One challenge was distinguishing an absent product from an existing product with zero stock. I used explicit missing-value handling and assertions rather than treating zero as false. I also verified that deleting an unknown SKU left the inventory unchanged. A controlled example gave two different keys the same hash and confirmed that both records remained accessible.

Hash tables used hashes to narrow a lookup and equality to identify the correct key. Collisions occurred when different keys mapped to the same hash or table position. CPython handled them through open addressing; separate chaining offered another approach. More collisions increased lookup work, so average O(1) performance depended on suitable hash distribution and capacity management. A warehouse system benefited from fast SKU retrieval, but it still needed consistent identifiers, quantity validation, and persistent storage. This assignment showed me why efficient access and correct edge-case behavior mattered together.

## Submission Status

The implementation and preparation run were completed. The IntelliJ run, GitHub commit, initial discussion post, and two peer responses remained to be completed. The separate submission_checklist.md was not supplied, so it had not been reviewed.

## References

- Python Software Foundation, [Design and History FAQ](https://docs.python.org/3/faq/design.html#how-are-dictionaries-implemented-in-cpython).
- Python Software Foundation, [CPython dictionary implementation](https://github.com/python/cpython/blob/main/Objects/dictobject.c).
