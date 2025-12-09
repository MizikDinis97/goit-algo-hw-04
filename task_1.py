import timeit
from tabulate import tabulate

# 1. MERGE SORT(Сортування злиттям)


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left, right):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# 2. INSERTION SORT(Сортування вставками)

def insertion_sort(lst):
    lst = lst.copy()
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst


# 3. SORTING WORDS

def merge_sort_words(words):
    return merge_sort(words)


def insertion_sort_words(words):
    return insertion_sort(words)


# 4. SORTING DICTIONARIES BY KEY

def merge_sort_dicts(arr, key):
    return merge_sort(arr, key=lambda x: x[key])


def merge_sort(arr, key=lambda x: x):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge_dicts(
        merge_sort(left_half, key),
        merge_sort(right_half, key),
        key
    )


def merge_dicts(left, right, key):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def insertion_sort_dicts(arr, key):
    arr = arr.copy()
    for i in range(1, len(arr)):
        value = arr[i]
        j = i - 1
        while j >= 0 and key(value) < key(arr[j]):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = value
    return arr

# 5. TIME TESTS


def measure_time(func, data, repeat=3):
    return min(
        timeit.timeit(lambda: func(data), number=1)
        for _ in range(repeat)
    )


def main():
    numbers = [7, 12, 3, 5, 8, 11, 20, 1, 6, 14]
    words = ["banana", "apple", "pear", "orange", "kiwi"]
    dicts = [
        {"name": "John", "age": 32},
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 40},
    ]

    table = []

    # Numeric list
    table.append([
        "Numbers",
        measure_time(merge_sort, numbers),
        measure_time(insertion_sort, numbers),
        measure_time(sorted, numbers)
    ])

    # Words
    table.append([
        "Words",
        measure_time(merge_sort_words, words),
        measure_time(insertion_sort_words, words),
        measure_time(sorted, words)
    ])

    # Dictionaries by key "age"
    table.append([
        "Dicts (by age)",
        measure_time(lambda data: merge_sort(data, key=lambda x: x["age"]), dicts),
        measure_time(lambda data: insertion_sort_dicts(data, key=lambda x: x["age"]), dicts),
        measure_time(lambda data: sorted(data, key=lambda x: x["age"]), dicts)
    ])

    print("\nRESULTS:\n")
    print(tabulate(
        table,
        headers=["Dataset", "Merge Sort", "Insertion Sort", "Timsort (sorted)"],
        floatfmt=".6f"
    ))


if __name__ == "__main__":
    main()