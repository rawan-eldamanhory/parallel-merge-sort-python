import random
from concurrent.futures import ThreadPoolExecutor

def merge(arr, left, mid, right):
    n1 = mid - left + 1
    n2 = right - mid

    left_array = arr[left:mid + 1]
    right_array = arr[mid + 1:right + 1]

    i = j = k = 0
    while i < n1 and j < n2:
        if left_array[i] <= right_array[j]:
            arr[left + k] = left_array[i]
            i += 1
        else:
            arr[left + k] = right_array[j]
            j += 1
        k += 1

    while i < n1:
        arr[left + k] = left_array[i]
        i += 1
        k += 1

    while j < n2:
        arr[left + k] = right_array[j]
        j += 1
        k += 1

def merge_sort_parallel(arr, left, right):
    if left < right:
        mid = left + (right - left) // 2

        with ThreadPoolExecutor(max_workers=2) as executor:
            future1 = executor.submit(merge_sort_parallel, arr, left, mid)
            future2 = executor.submit(merge_sort_parallel, arr, mid + 1, right)
            future1.result()
            future2.result()

        merge(arr, left, mid, right)

def print_array(arr):
    print(" ".join(str(num) for num in arr))

if __name__ == "__main__":
    arr = [random.randint(1, 100) for _ in range(10)]
    print("Unsorted array:", end=" ")
    print_array(arr)

    merge_sort_parallel(arr, 0, len(arr) - 1)

    print("Sorted array:", end=" ")
    print_array(arr)
    
    
    
    
'''
#include <iostream>
#include <vector>
#include <random>
#include <omp.h>

// Function to merge two sorted arrays
void merge(std::vector<int>& arr, int left, int mid, int right) {
    int n1 = mid - left + 1;
    int n2 = right - mid;

    std::vector<int> left_array(n1);
    std::vector<int> right_array(n2);

    for (int i = 0; i < n1; i++) {
        left_array[i] = arr[left + i];
    }
    for (int j = 0; j < n2; j++) {
        right_array[j] = arr[mid + 1 + j];
    }

    int i = 0, j = 0, k = left;

    while (i < n1 && j < n2) {
        if (left_array[i] <= right_array[j]) {
            arr[k] = left_array[i];
            i++;
        }
        else {
            arr[k] = right_array[j];
            j++;
        }
        k++;
    }

    while (i < n1) {
        arr[k] = left_array[i];
        i++;
        k++;
    }

    while (j < n2) {
        arr[k] = right_array[j];
        j++;
        k++;
    }
}

// Parallel Merge Sort function
void merge_sort_parallel(std::vector<int>& arr, int left, int right) {
    if (left < right) {
        int mid = left + (right - left) / 2;

        #pragma omp parallel sections
        {
            #pragma omp section
            {
                merge_sort_parallel(arr, left, mid);
            }

            #pragma omp section
            {
                merge_sort_parallel(arr, mid + 1, right);
            }
        }

        merge(arr, left, mid, right);
    }
}

// Print the sorted array
void print_array(const std::vector<int>& arr) {
    for (int num : arr) {
        std::cout << num << " ";
    }
    std::cout << std::endl;
}

int main() {
    // Generate a random array
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<int> dis(1, 100);

    std::vector<int> arr(10);
    for (int& num : arr) {
        num = dis(gen);
    }

    // Print the unsorted array
    std::cout << "Unsorted array: ";
    print_array(arr);

    // Sort the array in parallel
    merge_sort_parallel(arr, 0, arr.size() - 1);

    // Print the sorted array
    std::cout << "Sorted array: ";
    print_array(arr);

    return 0;
}
'''