#!/usr/bin/env python3
"""Selection sort — O(n²) with minimum swaps."""
import sys, random
def selection_sort(arr):
    swaps = 0
    for i in range(len(arr)):
        m = min(range(i, len(arr)), key=arr.__getitem__)
        if m != i: arr[i], arr[m] = arr[m], arr[i]; swaps += 1
    return swaps
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    arr = random.sample(range(n*5), n)
    s = selection_sort(arr)
    print(f"Sorted {n} items with {s} swaps: {arr[:15]}")
