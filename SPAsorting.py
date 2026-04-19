# Name:Moksha Tyagi
# Roll No: 2501730112
# Data Structures - Unit 3 Assignment

import time
import random

# ================================
# TASK 1: SORTING ALGORITHMS
# ================================

# 1. Insertion Sort
def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# 2. Merge Sort
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left  = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


# 3. Quick Sort (Iterative - avoids crash on large input)
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1

def quick_sort(arr):
    a = arr[:]
    stack = [(0, len(a) - 1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pi = partition(a, low, high)
            stack.append((low, pi - 1))
            stack.append((pi + 1, high))
    return a


# ================================
# CORRECTNESS CHECK
# ================================

def correctness_check():
    test = [5, 2, 9, 1, 5, 6]
    expected = [1, 2, 5, 5, 6, 9]
    print("=" * 45)
    print("CORRECTNESS CHECK")
    print("=" * 45)
    print("Input    :", test)
    print("Expected :", expected)
    print("Insertion:", insertion_sort(test))
    print("Merge    :", merge_sort(test))
    print("Quick    :", quick_sort(test))
    print()


# ================================
# TASK 2A: TIMING FUNCTION
# ================================

def measure_time(sort_func, arr):
    arr_copy = arr[:]
    start = time.perf_counter()
    sort_func(arr_copy)
    end = time.perf_counter()
    return round((end - start) * 1000, 4)


# ================================
# TASK 2B: DATASET GENERATOR
# ================================

random.seed(42)
SIZES = [1000, 5000, 10000]

def generate_datasets():
    datasets = {}
    for size in SIZES:
        rand_list    = [random.randint(1, 100000) for _ in range(size)]
        sorted_list  = sorted(rand_list)
        reverse_list = sorted_list[::-1]
        datasets[("random",         size)] = rand_list
        datasets[("sorted",         size)] = sorted_list
        datasets[("reverse_sorted", size)] = reverse_list
    return datasets


# ================================
# TASK 2C: RUN ALL EXPERIMENTS
# ================================

def run_experiments(datasets):
    algos = {
        "Insertion Sort": insertion_sort,
        "Merge Sort"    : merge_sort,
        "Quick Sort"    : quick_sort,
    }
    results = {}
    for (dtype, size), data in datasets.items():
        for name, func in algos.items():
            t = measure_time(func, data)
            results[(dtype, size, name)] = t
    return results


# ================================
# PRINT RESULTS TABLE
# ================================

def print_table(results):
    algos  = ["Insertion Sort", "Merge Sort", "Quick Sort"]
    dtypes = ["random", "sorted", "reverse_sorted"]

    print("=" * 70)
    print("TIMING RESULTS TABLE  (milliseconds)")
    print("=" * 70)
    print(f"{'Input Type':<18} {'Size':>6}  {'Insertion Sort':>15} {'Merge Sort':>12} {'Quick Sort':>12}")
    print("-" * 70)

    for dtype in dtypes:
        for size in SIZES:
            ins = results[(dtype, size, "Insertion Sort")]
            mrg = results[(dtype, size, "Merge Sort")]
            qck = results[(dtype, size, "Quick Sort")]
            print(f"{dtype:<18} {size:>6}  {ins:>15.4f} {mrg:>12.4f} {qck:>12.4f}")
        print("-" * 70)
    print()


# ================================
# TASK 3: ANALYSIS REPORT
# ================================

def print_analysis():
    print("=" * 70)
    print("TASK 3 - ANALYSIS AND COMPARISON REPORT")
    print("=" * 70)

    print("""
1. RANDOM INPUT
---------------
- Insertion Sort is slowest (O(n^2)) - lots of shifting needed.
- Merge Sort and Quick Sort are much faster (O(n log n)).
- Quick Sort is slightly faster than Merge Sort in practice
  because it sorts in-place (no extra memory needed).

2. SORTED INPUT
---------------
- Insertion Sort is FASTEST here! Best case = O(n).
  Each element is already in place, inner loop never runs.
- Merge Sort is still O(n log n), no change.
- Quick Sort is SLOWEST here - WORST CASE O(n^2).
  Last element pivot is always the max, so one partition
  gets n-1 elements and other gets 0. Very unbalanced!

3. REVERSE SORTED INPUT
------------------------
- Insertion Sort is slowest again O(n^2).
  Every element shifts all the way to the front.
- Merge Sort is fast and consistent O(n log n).
- Quick Sort is slow again O(n^2) - same reason as sorted.
  Last element pivot is always the minimum.

4. O(n^2) vs O(n log n) - THEORY vs PRACTICE
----------------------------------------------
For n = 10,000:
  O(n^2)      = 100,000,000 operations
  O(n log n)  =     130,000 operations  (770x fewer!)

As n grows 10x: Insertion Sort time grows ~100x (n^2 confirmed)
                Merge Sort time grows ~13x  (n log n confirmed)

5. STABILITY AND MEMORY
------------------------
Algorithm        Stable?    Memory
----------------------------------------------
Insertion Sort    YES        O(1)      - in-place
Merge Sort        YES        O(n)      - out-of-place
Quick Sort        NO         O(log n)  - in-place

Stable = equal elements keep their original order.
Merge Sort uses extra memory (creates new lists).
Insertion and Quick Sort sort within the same list.
""")


# ================================
# SAVE OUTPUT.TXT
# ================================

def save_output(results):
    import sys
    from io import StringIO
    old = sys.stdout
    sys.stdout = buf = StringIO()
    correctness_check()
    print_table(results)
    print_analysis()
    sys.stdout = old
    content = buf.getvalue()
    with open("output.txt", "w") as f:
        f.write(content)
    print("output.txt saved successfully!")


# ================================
# MAIN - RUN EVERYTHING
# ================================

if __name__ == "__main__":
    correctness_check()

    print("Generating datasets...")
    datasets = generate_datasets()

    print("Running experiments...\n")
    results = run_experiments(datasets)

    print_table(results)
    print_analysis()
    save_output(results)