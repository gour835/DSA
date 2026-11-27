a = [9, 5, 4, 1, 3]

def BubbleSort(arr):
    for i in range(len(arr) -1):
        sort = False
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                sort = True
        if sort:
            break

    return arr

print(BubbleSort(a))
