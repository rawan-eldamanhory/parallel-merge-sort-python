# Parallel Merge Sort (Python)

This project demonstrates a **parallel implementation of the Merge Sort algorithm** using:
- Python with `ThreadPoolExecutor`
- (Optional) C++ implementation using OpenMP

The goal is to explore how divide-and-conquer algorithms can benefit from parallel execution.

---

## ✨ Features
- Merge Sort algorithm
- Parallel recursion using threads
- Random array generation
- Stable sorting
- Educational comparison with C++ OpenMP version

---

## 🧠 How It Works
1. The array is recursively divided into halves.
2. Each half is sorted in parallel using threads.
3. The sorted halves are merged into a final sorted array.

---

## ▶️ Example Output
Unsorted array: 11 24 68 84 15 27 38 56 38 21

Sorted array: 11 15 21 24 27 38 38 56 68 84

---

## 🚀 How to Run
```bash
python ParallelMergeSort.py
```

## ⚠️ Notes on Performance

Python parallelism is limited by the Global Interpreter Lock (GIL).

This implementation is mainly for educational purposes.

True performance gains can be observed in the C++ OpenMP version.

## 📚 Concepts Covered

Divide and Conquer

Parallel Programming

Thread Synchronization

Algorithm Analysis
