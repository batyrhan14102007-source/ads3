#A1 Bubble Sort
def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        swapped = False
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swapped = True
        if not swapped:
            break


    return arr
arr = [44, 89, 38, 56, 19, 16, 51, 35, 17, 21]
print("A1 Bubble Sort")
print(bubble_sort(arr))

#A2 Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    return merge(left_sorted, right_sorted)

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

my_list = [44, 89, 38, 56, 19, 16, 51, 35, 17, 21]
sorted_list = merge_sort(my_list)
print("A2 Merge sort")
print(sorted_list)


#A3 Quick sort
def Qsort_hoar(a):
    pivot = a[0]
    i = 1
    j = len(a) - 1
    while True:
        while i <= j and a[i] <= pivot:
            i += 1
        while i <= j and a[j] > pivot:
            j -= 1
        if i <= j:
            a[i], a[j] = a[j], a[i]
        else:
            break
    a[0], a[j] = a[j], a[0]
    return j

a = [44, 89, 38, 56, 19, 16, 51, 35, 17, 21]
print("A3 Quick sort")
Qsort_hoar(a)
print(a)

#B1 Hashing (Modulo)

def hashing(dataset,M):
    hash_table = [None] * M
    counter = 0
    for x in dataset:
        if counter == M:
            break
        index = x % M

        if hash_table[index] is None:
            hash_table[index] = x
        else:
            while hash_table[index] is not None:
                index = (index + 1) % M
            hash_table[index] = x
        counter +=1
    return hash_table
dataset = [44, 89, 38, 56, 19, 16, 51, 35, 17, 21]
M = 7
print("B1 Hashing (Modulo)")
print(hashing(dataset,M))


#B2 Binary Search

def Binary_Search(arr,target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low+high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1

dataset = [44, 89, 38, 56, 19, 16, 51, 35, 17, 21]
target_t2 = 89
sorted_dataset = sorted(dataset)
print("B2 Binary Search")
print(Binary_Search(sorted_dataset, target_t2))

#B3 Linear Search

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
arr = [44, 89, 38, 56, 19, 16, 51, 35, 17, 21]
target = 17
print("B3 Linear Search")
print(linear_search(arr, target))



