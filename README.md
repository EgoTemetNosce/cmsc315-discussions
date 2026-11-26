# Unit 7 Discussion: Sorting Algorithms

**Student:** Roman Dilone  
**Course:** CMSC 315

## Overview

I implemented and compared Bubble Sort and Merge Sort in Python. I retained the starter file’s TODO prompts and comments and added comments explaining comparisons, swaps, recursion, merging, and stability.

## Implementation

### Bubble Sort

I copied the input list to preserve the original data. I compared neighboring values and swapped them when they were out of order. Each pass moved the largest remaining value to the end of the unsorted portion. I added an early stopping condition when a complete pass required no swaps.

### Merge Sort

I divided the input into smaller halves, sorted each half recursively, and combined the results with a merge helper. I handled empty and single-element lists as base cases. During merging, I selected the left item when values were equal to preserve their original relative order.

## Execution

I ran the program through IntelliJ’s terminal from the project directory:

    python unit7_sorting/unit7_discussion.py

The program finished successfully and displayed:

    All sorting, input-preservation, and stability checks passed.

## Datasets and Edge Cases

I tested both algorithms with:

- An unsorted list containing eight values.
- A partially sorted list containing eight different values.
- An empty list.
- A single-element list.
- An already sorted list.
- A reverse-sorted list.
- Duplicate values.
- Negative values and zero.

I compared each numeric result with Python’s sorted() output using assertions. I also verified that both algorithms preserved the original input lists.

## Performance Results

I measured three runs per algorithm and reported the median elapsed time in milliseconds. I generated datasets before timing and performed correctness checks after timing.

| List Size | Input Order | Bubble Sort (ms) | Merge Sort (ms) |
| --- | --- | ---: | ---: |
| 100 | Random | 0.302 | 0.101 |
| 100 | Sorted | 0.004 | 0.075 |
| 100 | Reverse | 0.376 | 0.079 |
| 500 | Random | 7.154 | 0.474 |
| 500 | Sorted | 0.014 | 0.342 |
| 500 | Reverse | 8.017 | 0.353 |
| 1000 | Random | 26.293 | 0.993 |
| 1000 | Sorted | 0.031 | 0.695 |
| 1000 | Reverse | 32.276 | 0.708 |

These measurements came from my execution and could vary across computers and runs.

I observed that Merge Sort performed better on larger random and reverse-sorted lists. Bubble Sort performed better on already sorted lists because it stopped after one pass without swaps.

## Complexity and Trade-Offs

| Algorithm | Best Time | Average Time | Worst Time | Stable |
| --- | --- | --- | --- | --- |
| Bubble Sort with early stopping | O(n) | O(n²) | O(n²) | Yes |
| Merge Sort implemented here | O(n log n) | O(n log n) | O(n log n) | Yes |

I identified Bubble Sort as straightforward to implement but inefficient for large, unordered datasets. I recognized that partially sorted input did not always guarantee fast Bubble Sort performance.

My Bubble Sort implementation used O(n) additional storage because it copied the input. My Merge Sort implementation used O(n) peak additional storage and O(log n) recursion depth.

## Real-World Application

I created a streaming recommendation example that sorted content by rating from highest to lowest. I compared ratings without using titles as tie breakers.

Both algorithms kept Premiere A before Premiere B when their ratings were equal. I verified this behavior with assertions.

I identified Merge Sort as suitable for large recommendation lists requiring stable ordering. Its independent halves could be sorted by separate workers and merged afterward. However, I recognized that distributed execution would introduce communication, coordination, and memory costs. My program demonstrated sequential sorting and did not implement parallel processing.

## Input Limitations

I designed the numeric datasets to contain mutually comparable values. I did not add validation for incompatible mixed types, such as integers and strings, which could raise TypeError.

## Reflection

I practiced implementing two sorting strategies and learned how their structures affected efficiency. Bubble Sort compared neighboring values and swapped them when they were out of order. Merge Sort divided a list recursively and merged sorted halves. I also learned that stability depended on comparison choices: I avoided swapping equal values in Bubble Sort and selected the left item first on ties during merging.

The most challenging part was tracking the two merge indices and appending leftover elements without losing values. I addressed this with separate indices, comments, and assertions against Python’s sorted() results. I checked empty lists, single items, duplicates, negative numbers, and different input orderings. I also verified that neither algorithm changed the original input.

The timing results showed that Merge Sort scaled better on larger random and reverse-sorted datasets because its work grew as O(n log n), compared with Bubble Sort’s O(n²) average and worst cases. However, early stopping made Bubble Sort efficient on already sorted inputs. I considered Merge Sort appropriate for large streaming recommendation lists requiring stability, while recognizing its memory costs and the coordination overhead of parallel execution.
