def quick_sort(arr):
    n = len(arr)
    if n <= 1:
        return arr

    pivot = arr[n // 2]
    left = []
    right = []

    for num in arr :
        if num < pivot :
            left.append(num)
        elif num > pivot :
            right.append(num)

    return quick_sort(left) + [pivot] + quick_sort(right)

# data는 10자리수에서 100자리수로 정렬된 데이터 10개
data = [64, 34, 25, 12, 22, 11, 90, 88, 76, 50]
data_foo = data.copy()
sorted_data = quick_sort(data_foo)
print("before:", data)
print("after:", sorted_data)