# Sorting Algorithms Performance Visualization

This repository contains a Python program that **analyzes and compares the performance of Merge Sort and Quick Sort** by measuring their execution time for increasing input sizes and visualizing the results using a line graph.


## 🎯 Objective

To study how different sorting algorithms perform as the input size grows and to visually compare their execution times for better understanding of time complexity.


## 🧠 Algorithms Implemented

### 🔹 Merge Sort
- Divide and Conquer approach
- Stable sorting algorithm
- Time Complexity: `O(n log n)` (best, average, worst)

### 🔹 Quick Sort
- Divide and Conquer approach using pivot partitioning
- Efficient in practice
- Average Time Complexity: `O(n log n)`
- Worst Case Time Complexity: `O(n²)`


## ⚙️ Methodology

1. Generate random arrays of different sizes.
2. Apply Merge Sort and Quick Sort on identical datasets.
3. Measure execution time using Python’s `time` module.
4. Plot execution time vs input size using `Matplotlib`.

## 📊 Input Sizes Used

text
[1000, 2000, 4000, 6000, 8000, 10000]

# code structure
SortingVisualization.py
├── merge_sort()
├── quick_sort()
├── performance measurement
└── matplotlib visualization


<img width="800" height="500" alt="Sorting  Vizualization" src="https://github.com/user-attachments/assets/28b460c3-d7ae-40fa-9213-747ffb4c49b5" />


