def bubble_sort(arr) :
    n = len(arr)
    for end in range(n-1, 0, -1) :
        for current in range(0, end) :
            if arr[current] > arr[current+1] :
                arr[current], arr[current+1] = arr[current+1], arr[current]
    return arr

# data는 10자리수에서 100자리수로 정렬된 데이터 10개
data = [64, 34, 25, 12, 22, 11, 90, 88, 76, 50]
data_foo = data.copy()
sorted_data = bubble_sort(data_foo)
print("before:", data)
print("after:", sorted_data)