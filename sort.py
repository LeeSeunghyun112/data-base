def min_index(arr):
    n = len(arr)
    for i in range(0, n-1):
        min_index - i
        for j in range(i+1, n):
            if(arr[j] < arr[min_index]):
                min_index = j
            # temp = arr[i]
            # arr[i] = arr[min_index]
            # arr[min_index] = temp
            arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr
            


test_arr = [5,2,9,1,15,6]

# print("test_arr: ", test_arr)
# foo= min_index(test_arr)
# print(foo)

# insertion sort
def insertion_sort(arr):
    for i in range(0, len(arr)):
        for j in range(i, 0, -1):
            if  arr[j-1] > arr[j]:
                arr[j-1], arr[j] = arr[j], arr[j-1]
        return arr

before = [31,5,9,12,15]

print("before: ", before)
before = insertion_sort(before)
print("after: ", before)