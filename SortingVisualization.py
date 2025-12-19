import random
import time
import matplotlib.pyplot as plt

# ---------------- Merge Sort ----------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

# ---------------- Quick Sort ----------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

# ---------------- Performance Testing ----------------
input_sizes = [1000, 2000, 4000, 6000, 8000, 10000]
merge_times = []
quick_times = []

for size in input_sizes:
    data = [random.randint(1, 100000) for _ in range(size)]

    # Measure Merge Sort time
    start = time.time()
    merge_sort(data.copy())
    merge_times.append(time.time() - start)

    # Measure Quick Sort time
    start = time.time()
    quick_sort(data.copy())
    quick_times.append(time.time() - start)

# ---------------- Plotting ----------------
plt.figure(figsize=(8, 5))
plt.plot(input_sizes, merge_times, marker='o', label='Merge Sort')
plt.plot(input_sizes, quick_times, marker='s', label='Quick Sort')

plt.xlabel("Input Size (Number of Elements)")
plt.ylabel("Execution Time (seconds)")
plt.title("Performance Comparison of Merge Sort and Quick Sort")
plt.legend()
plt.grid(True)
plt.show()
