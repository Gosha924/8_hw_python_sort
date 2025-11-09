from  unittest import TestCase, main

from bubble_sort import bubble_sort
from quick_sort import quick_sort
from merge_sort import merge_sort
from heap_sort import heap_sort


class testSort(TestCase):
    def test_empty_array(self):
        input_arr = []
        expected = []

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_single_element(self):
        input_arr = [5]
        expected = [5]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_already_sorted(self):
        input_arr = [1, 2, 3, 4, 5]
        expected = [1, 2, 3, 4, 5]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_reverse_sorted(self):
        input_arr = [5, 4, 3, 2, 1]
        expected = [1, 2, 3, 4, 5]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_random_numbers(self):
        """Тест случайных чисел"""
        input_arr = [3, 1, 4, 1, 5, 9, 2, 6]
        expected = [1, 1, 2, 3, 4, 5, 6, 9]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_all_same_elements(self):
        input_arr = [1, 1, 1, 1]
        expected = [1, 1, 1, 1]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_negative_numbers(self):
        input_arr = [-3, -1, -2, -5]
        expected = [-5, -3, -2, -1]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_mixed_positive_negative(self):
        input_arr = [3, -1, 0, -2, 5]
        expected = [-2, -1, 0, 3, 5]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_large_numbers(self):

        input_arr = [1000, 100, 10, 1]
        expected = [1, 10, 100, 1000]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)

    def test_three_elements(self):
        input_arr = [3, 1, 2]
        expected = [1, 2, 3]

        self.assertEqual(bubble_sort(input_arr.copy()), expected)
        self.assertEqual(quick_sort(input_arr.copy()), expected)
        self.assertEqual(merge_sort(input_arr.copy()), expected)
        self.assertEqual(heap_sort(input_arr.copy()), expected)



def run_tests():
    """Запуск тестов"""
    main(verbosity=2)


run_tests()