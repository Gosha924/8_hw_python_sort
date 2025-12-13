def heapify(array, n, i):
    """Функция для создания кучи"""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and array[i] < array[left]:
        largest = left
    if right < n and array[largest] < array[right]:
        largest = right
    if largest != i:
        array[i], array[largest] = array[largest], array[i]
        heapify(array, n, largest)


def heap_sort(array):
    new_array = array[:]
    lenn = len(new_array)
    for i in range(lenn // 2 - 1, -1, -1):
        heapify(new_array, lenn, i)
    for i in range(lenn - 1, 0, -1):
        new_array[i], new_array[0] = new_array[0], new_array[i]
        heapify(new_array, i , 0)
    return new_array
