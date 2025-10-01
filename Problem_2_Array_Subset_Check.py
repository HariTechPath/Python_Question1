"""
PROBLEM 2: ARRAY SUBSET VERIFICATION - ADVANCED DATA STRUCTURE ANALYSIS

Problem Statement:
You are working with large-scale data processing systems where you need to efficiently determine 
if one array is a subset of another array. This is a common operation in data validation, 
feature engineering, and data quality checks.

Given two arrays arr1 and arr2, determine whether arr2 is a subset of arr1.
arr2 is considered a subset of arr1 if every element in arr2 is present in arr1 
(including duplicates - if arr2 has element X appearing twice, arr1 must have X appearing 
at least twice).

Requirements:
1. Handle arrays with up to 1,000,000 elements efficiently
2. Support multiple data types (integers, strings, floats)
3. Handle duplicate elements correctly
4. Optimize for both time and space complexity
5. Handle edge cases gracefully (empty arrays, null values, etc.)

Sample Input/Output:
Input: arr1 = [11, 1, 13, 21, 3, 7], arr2 = [11, 3, 7, 1]
Output: True (arr2 is a subset of arr1)

Input: arr1 = [1, 2, 3, 4, 5, 6], arr2 = [1, 2, 4]
Output: True (arr2 is a subset of arr1)

Input: arr1 = [10, 5, 2, 23, 19], arr2 = [19, 5, 3]
Output: False (arr2 is not a subset of arr1 - missing element 3)

Constraints:
- 0 <= len(arr1), len(arr2) <= 1,000,000
- -10^9 <= arr1[i], arr2[i] <= 10^9 (for integer elements)
- Elements can be integers, strings, or floats
- Empty arrays are valid inputs
- arr2 can be larger than arr1 (will always return False)

Test Cases:

Test Case 1 (Easy): Basic subset check
Input: arr1 = [11, 1, 13, 21, 3, 7], arr2 = [11, 3, 7, 1]
Expected: True

Test Case 2 (Easy): Not a subset
Input: arr1 = [10, 5, 2, 23, 19], arr2 = [19, 5, 3]
Expected: False

Test Case 3 (Easy): Empty subset
Input: arr1 = [1, 2, 3], arr2 = []
Expected: True (empty set is subset of any set)

Test Case 4 (Easy): Identical arrays
Input: arr1 = [1, 2, 3, 4, 5], arr2 = [1, 2, 3, 4, 5]
Expected: True

Test Case 5 (Medium): Duplicate elements handling
Input: arr1 = [1, 2, 2, 3, 4], arr2 = [2, 2, 3]
Expected: True

Test Case 6 (Medium): Duplicate elements - insufficient count
Input: arr1 = [1, 2, 2, 3, 4], arr2 = [2, 2, 2, 3]
Expected: False (arr1 only has two 2's, arr2 needs three)

Test Case 7 (Medium): Large dataset performance
Input: arr1 = list(range(100000)), arr2 = list(range(50000, 60000))
Expected: True (should complete within 2 seconds)

Test Case 8 (Hard): Mixed data types
Input: arr1 = [1, 'a', 2.5, True, None], arr2 = ['a', 2.5, True]
Expected: True

Test Case 9 (Hard): Floating point precision
Input: arr1 = [0.1, 0.2, 0.3], arr2 = [0.1, 0.2]
Expected: True (handle floating point comparisons correctly)

Test Case 10 (Extremely Hard): Memory optimization with massive datasets
Input: arr1 = [random.randint(1, 1000) for _ in range(1000000)], 
       arr2 = [random.randint(1, 1000) for _ in range(500000)]
Expected: Efficient solution using minimal memory, should handle without memory overflow
"""

import random
from collections import Counter
from typing import List, Union, Any
import time

def is_subset_counter(arr1: List[Any], arr2: List[Any]) -> bool:
    """
    Solution using Counter for efficient duplicate handling
    Time Complexity: O(n + m)
    Space Complexity: O(n + m)
    """
    if len(arr2) == 0:
        return True  # Empty set is subset of any set
    
    if len(arr2) > len(arr1):
        return False  # arr2 can't be subset if it's larger
    
    counter1 = Counter(arr1)
    counter2 = Counter(arr2)
    
    # Check if every element in arr2 exists in arr1 with sufficient count
    for element, count in counter2.items():
        if counter1[element] < count:
            return False
    
    return True

def is_subset_optimized(arr1: List[Any], arr2: List[Any]) -> bool:
    """
    Memory-optimized solution for very large datasets
    Time Complexity: O(n + m)
    Space Complexity: O(min(n, m))
    """
    if len(arr2) == 0:
        return True
    
    if len(arr2) > len(arr1):
        return False
    
    # Use smaller array for counting to save memory
    if len(arr2) <= len(arr1):
        counter = Counter(arr2)
        for element in arr1:
            if element in counter:
                counter[element] -= 1
                if counter[element] == 0:
                    del counter[element]
                if not counter:  # All elements found
                    return True
        return len(counter) == 0
    else:
        # Fallback to full counting
        return is_subset_counter(arr1, arr2)

def is_subset_set(arr1: List[Any], arr2: List[Any]) -> bool:
    """
    Set-based solution (only works if duplicates don't matter)
    This is included for educational purposes but won't handle duplicates correctly
    """
    if len(arr2) == 0:
        return True
    
    set1 = set(arr1)
    return all(element in set1 for element in arr2)

def generate_test_data():
    """Generate test data for validation"""
    test_cases = [
        # Test Case 1: Basic subset
        ([11, 1, 13, 21, 3, 7], [11, 3, 7, 1], True),
        
        # Test Case 2: Not a subset
        ([10, 5, 2, 23, 19], [19, 5, 3], False),
        
        # Test Case 3: Empty subset
        ([1, 2, 3], [], True),
        
        # Test Case 4: Identical arrays
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], True),
        
        # Test Case 5: Duplicate elements
        ([1, 2, 2, 3, 4], [2, 2, 3], True),
        
        # Test Case 6: Insufficient duplicates
        ([1, 2, 2, 3, 4], [2, 2, 2, 3], False),
        
        # Test Case 7: Large dataset
        (list(range(100000)), list(range(50000, 60000)), True),
        
        # Test Case 8: Mixed data types
        ([1, 'a', 2.5, True, None], ['a', 2.5, True], True),
        
        # Test Case 9: Floating point
        ([0.1, 0.2, 0.3], [0.1, 0.2], True),
        
        # Test Case 10: Performance test
        ([random.randint(1, 1000) for _ in range(10000)], 
         [random.randint(1, 1000) for _ in range(5000)], None)  # Result varies
    ]
    
    return test_cases

def validate_solution():
    """Validate all solutions against test cases"""
    test_cases = generate_test_data()
    
    print("Testing Array Subset Solutions:")
    print("=" * 50)
    
    for i, (arr1, arr2, expected) in enumerate(test_cases[:9], 1):  # Skip random test
        result_counter = is_subset_counter(arr1, arr2)
        result_optimized = is_subset_optimized(arr1, arr2)
        
        print(f"Test Case {i}:")
        print(f"  arr1: {arr1[:10]}{'...' if len(arr1) > 10 else ''}")
        print(f"  arr2: {arr2[:10]}{'...' if len(arr2) > 10 else ''}")
        print(f"  Expected: {expected}")
        print(f"  Counter Result: {result_counter}")
        print(f"  Optimized Result: {result_optimized}")
        print(f"  Status: {'✅ PASS' if result_counter == expected == result_optimized else '❌ FAIL'}")
        print()
    
    # Performance test
    print("Performance Test (Test Case 10):")
    large_arr1 = [random.randint(1, 1000) for _ in range(100000)]
    large_arr2 = [random.randint(1, 1000) for _ in range(50000)]
    
    start_time = time.time()
    result = is_subset_counter(large_arr1, large_arr2)
    counter_time = time.time() - start_time
    
    start_time = time.time()
    result_opt = is_subset_optimized(large_arr1, large_arr2)
    optimized_time = time.time() - start_time
    
    print(f"  Counter solution: {counter_time:.4f}s")
    print(f"  Optimized solution: {optimized_time:.4f}s")
    print(f"  Results match: {'✅' if result == result_opt else '❌'}")
    print()

def demonstrate_edge_cases():
    """Demonstrate edge cases and data type handling"""
    print("Edge Cases Demonstration:")
    print("=" * 50)
    
    # Edge case: Empty arrays
    print("1. Empty arrays:")
    print(f"   Empty subset: {is_subset_counter([1, 2, 3], [])}")
    print(f"   Empty parent: {is_subset_counter([], [1, 2, 3])}")
    
    # Edge case: Duplicates
    print("\n2. Duplicate handling:")
    print(f"   Sufficient duplicates: {is_subset_counter([1, 2, 2, 3], [2, 2])}")
    print(f"   Insufficient duplicates: {is_subset_counter([1, 2, 2, 3], [2, 2, 2])}")
    
    # Edge case: Mixed types
    print("\n3. Mixed data types:")
    mixed_arr1 = [1, 'hello', 3.14, True, None]
    mixed_arr2 = ['hello', 3.14, True]
    print(f"   Mixed types: {is_subset_counter(mixed_arr1, mixed_arr2)}")
    
    # Edge case: Floating point
    print("\n4. Floating point precision:")
    float_arr1 = [0.1, 0.2, 0.3]
    float_arr2 = [0.1, 0.2]
    print(f"   Floating point: {is_subset_counter(float_arr1, float_arr2)}")

if __name__ == "__main__":
    validate_solution()
    demonstrate_edge_cases()
