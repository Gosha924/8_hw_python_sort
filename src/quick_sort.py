def quick_sort(array):
    if len(array) <= 1:
        return array
    elem = array[len(array) // 2]
    left = [x for x in array if x < elem]
    middle = [x for x in array if x == elem]
    right = [x for x in array if x > elem]
    return  quick_sort(left) + middle + quick_sort(right)