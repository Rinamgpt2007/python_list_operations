import unittest

class TestListOperations(unittest.TestCase):
    
    def test_sum_elements(self):
        sample_list = [1, 2, 3, 4, 5]
        self.assertEqual(sum(sample_list), 15)

    def test_find_max(self):
        sample_list = [10, 45, 2, 99, 4]
        self.assertEqual(max(sample_list), 99)

    def test_list_length(self):
        sample_list = [1, 2, 3]
        self.assertEqual(len(sample_list), 3)

if __name__ == '__main__':
    unittest.main()