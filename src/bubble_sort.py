def bubble_sort(array):
    new_array = array[:]
    for i in range(len(new_array) - 1):
        for j in range(len(new_array) - 1 - i):
            if new_array[j] > new_array[j+ 1]:
                new_array[j], new_array[j+1] = new_array[j+1], new_array[j]
    return new_array
