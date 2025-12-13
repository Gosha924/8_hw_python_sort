import pytest
import sys
from src.bubble_sort import bubble_sort
from src.quick_sort import quick_sort
from src.merge_sort import merge_sort
from src.heap_sort import heap_sort

SORT_FUNCTIONS = [
    bubble_sort,
    quick_sort,
    merge_sort,
    heap_sort
]

TEST_CASES = [
    ([], [], 'empty_array'),
    ([5], [5], 'single_element'),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 'already_sorted'),
    ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5], 'reverse_sorted'),
    ([3, 1, 4, 1, 5, 9, 2, 6], [1, 1, 2, 3, 4, 5, 6, 9], 'random_numbers'),
    ([1, 1, 1, 1], [1, 1, 1, 1], 'all_same_elements'),
    ([-3, -1, -2, -5], [-5, -3, -2, -1], 'negative_numbers'),
    ([3, -1, 0, -2, 5], [-2, -1, 0, 3, 5], 'mixed_positive_negative'),
    ([1000, 100, 10, 1], [1, 10, 100, 1000], 'large_numbers'),
    ([3, 1, 2], [1, 2, 3], 'three_elements'),
    ([5, 2, 8, 1, 9, 3], [1, 2, 3, 5, 8, 9], 'more_random'),
    ([1, 2], [1, 2], 'two_elements_sorted'),
    ([2, 1], [1, 2], 'two_elements_reverse'),
]

@pytest.mark.parametrize('sort_func', SORT_FUNCTIONS, ids=lambda f: f.__name__)
@pytest.mark.parametrize('input_arr,expected,test_name', TEST_CASES)
def test_sort_functions(sort_func, input_arr, expected, test_name):
    """Тестирует все функции сортировки на всех тестовых случаях."""
    result = sort_func(input_arr.copy())
    assert result == expected, f"{sort_func.__name__} failed on {test_name}"
    

if __name__ =='__main__':
    sys.exit(pytest.main([__file__, '-v']))