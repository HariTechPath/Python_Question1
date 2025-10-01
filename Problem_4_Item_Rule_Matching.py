"""
PROBLEM 4: ADVANCED ITEM RULE MATCHING - DATA FILTERING AND ANALYSIS

Problem Statement:
You are building a recommendation system for an e-commerce platform that needs to efficiently 
filter and match items based on dynamic rules. The system processes millions of items and 
must handle complex filtering criteria in real-time.

Given an array of items where each item is represented as [type, color, name], and a rule 
specified by ruleKey and ruleValue, you need to count how many items match the given rule.

Each item matches the rule if:
- ruleKey == "type" and ruleValue == item[0]
- ruleKey == "color" and ruleValue == item[1]  
- ruleKey == "name" and ruleValue == item[2]

Requirements:
1. Handle arrays with up to 10 million items efficiently
2. Support multiple rule types and values
3. Optimize for both single rule and batch rule processing
4. Handle edge cases (empty arrays, invalid rules, etc.)
5. Provide detailed analytics on matching patterns
6. Support case-sensitive and case-insensitive matching

Sample Input/Output:
Input: items = [["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]]
       ruleKey = "color", ruleValue = "silver"
Output: 1

Input: items = [["phone", "blue", "pixel"], ["computer", "silver", "phone"], ["phone", "gold", "iphone"]]
       ruleKey = "type", ruleValue = "phone"
Output: 2

Constraints:
- 1 <= len(items) <= 10,000,000
- Each item has exactly 3 elements: [type, color, name]
- ruleKey is one of: "type", "color", "name"
- ruleValue is a non-empty string
- All strings are case-sensitive
- Items can have duplicate entries

Test Cases:

Test Case 1 (Easy): Basic type matching
Input: items = [["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]]
       ruleKey = "type", ruleValue = "phone"
Expected: 2

Test Case 2 (Easy): Color matching
Input: items = [["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]]
       ruleKey = "color", ruleValue = "silver"
Expected: 1

Test Case 3 (Easy): Name matching
Input: items = [["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]]
       ruleKey = "name", ruleValue = "pixel"
Expected: 1

Test Case 4 (Easy): No matches
Input: items = [["phone", "blue", "pixel"], ["computer", "silver", "lenovo"]]
       ruleKey = "color", ruleValue = "red"
Expected: 0

Test Case 5 (Medium): Large dataset performance
Input: 100,000 items with mixed types/colors/names
       ruleKey = "type", ruleValue = "phone"
Expected: Processing completes within 1 second

Test Case 6 (Medium): Duplicate items
Input: items = [["phone", "blue", "pixel"], ["phone", "blue", "pixel"], ["phone", "blue", "pixel"]]
       ruleKey = "type", ruleValue = "phone"
Expected: 3 (count all duplicates)

Test Case 7 (Medium): Case sensitivity
Input: items = [["Phone", "Blue", "Pixel"], ["phone", "blue", "pixel"]]
       ruleKey = "type", ruleValue = "phone"
Expected: 1 (case-sensitive matching)

Test Case 8 (Hard): Memory optimization
Input: 10,000,000 items that exceed available RAM
Expected: Efficient processing without memory overflow

Test Case 9 (Hard): Batch rule processing
Input: 1,000,000 items, 100 different rules
Expected: Efficient batch processing with optimized algorithms

Test Case 10 (Extremely Hard): Real-time streaming with complex rules
Input: Continuous stream of 1M items/minute with dynamic rule changes
Expected: Sub-second response time with incremental processing
"""

from typing import List, Dict, Tuple, Any
import time
import random
from collections import defaultdict, Counter

def count_matches_basic(items: List[List[str]], ruleKey: str, ruleValue: str) -> int:
    """
    Basic solution using simple iteration
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    count = 0
    rule_index = {"type": 0, "color": 1, "name": 2}[ruleKey]
    
    for item in items:
        if item[rule_index] == ruleValue:
            count += 1
    
    return count

def count_matches_optimized(items: List[List[str]], ruleKey: str, ruleValue: str) -> int:
    """
    Optimized solution using list comprehension
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    rule_index = {"type": 0, "color": 1, "name": 2}[ruleKey]
    return sum(1 for item in items if item[rule_index] == ruleValue)

def count_matches_vectorized(items: List[List[str]], ruleKey: str, ruleValue: str) -> int:
    """
    Vectorized solution using numpy (for very large datasets)
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    import numpy as np
    
    rule_index = {"type": 0, "color": 1, "name": 2}[ruleKey]
    items_array = np.array(items)
    return np.sum(items_array[:, rule_index] == ruleValue)

def preprocess_items(items: List[List[str]]) -> Dict[str, List[int]]:
    """
    Preprocess items for faster batch querying
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    type_indices = defaultdict(list)
    color_indices = defaultdict(list)
    name_indices = defaultdict(list)
    
    for i, item in enumerate(items):
        type_indices[item[0]].append(i)
        color_indices[item[1]].append(i)
        name_indices[item[2]].append(i)
    
    return {
        "type": dict(type_indices),
        "color": dict(color_indices),
        "name": dict(name_indices)
    }

def count_matches_preprocessed(preprocessed: Dict[str, Dict[str, List[int]]], 
                             ruleKey: str, ruleValue: str) -> int:
    """
    Fast lookup using preprocessed data
    Time Complexity: O(1) for lookup
    Space Complexity: O(n) for preprocessing
    """
    return len(preprocessed[ruleKey].get(ruleValue, []))

def batch_count_matches(items: List[List[str]], rules: List[Tuple[str, str]]) -> List[int]:
    """
    Process multiple rules efficiently
    Time Complexity: O(n * m) where m is number of rules
    Space Complexity: O(m)
    """
    results = []
    
    for ruleKey, ruleValue in rules:
        count = count_matches_optimized(items, ruleKey, ruleValue)
        results.append(count)
    
    return results

def analyze_item_patterns(items: List[List[str]]) -> Dict[str, Any]:
    """
    Analyze patterns in the item dataset
    """
    analysis = {}
    
    # Count by type, color, name
    types = [item[0] for item in items]
    colors = [item[1] for item in items]
    names = [item[2] for item in items]
    
    analysis['type_distribution'] = Counter(types)
    analysis['color_distribution'] = Counter(colors)
    analysis['name_distribution'] = Counter(names)
    
    # Most common combinations
    combinations = [f"{item[0]}-{item[1]}-{item[2]}" for item in items]
    analysis['combination_distribution'] = Counter(combinations)
    
    return analysis

def generate_test_data():
    """Generate test data for validation"""
    test_cases = [
        # Test Case 1: Basic type matching
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]], 
         "type", "phone", 2),
        
        # Test Case 2: Color matching
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]], 
         "color", "silver", 1),
        
        # Test Case 3: Name matching
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]], 
         "name", "pixel", 1),
        
        # Test Case 4: No matches
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"]], 
         "color", "red", 0),
        
        # Test Case 5: Duplicate items
        ([["phone", "blue", "pixel"], ["phone", "blue", "pixel"], ["phone", "blue", "pixel"]], 
         "type", "phone", 3),
        
        # Test Case 6: Case sensitivity
        ([["Phone", "Blue", "Pixel"], ["phone", "blue", "pixel"]], 
         "type", "phone", 1),
        
        # Test Case 7: Empty array
        ([], "type", "phone", 0),
        
        # Test Case 8: Single item
        ([["phone", "blue", "pixel"]], "type", "phone", 1),
        
        # Test Case 9: Complex matching
        ([["laptop", "black", "macbook"], ["phone", "black", "iphone"], ["tablet", "white", "ipad"]], 
         "color", "black", 2),
        
        # Test Case 10: Mixed data
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"], 
          ["tablet", "blue", "ipad"], ["watch", "gold", "apple"]], 
         "color", "blue", 2)
    ]
    
    return test_cases

def generate_large_dataset(n_items: int = 100000) -> List[List[str]]:
    """Generate large dataset for performance testing"""
    types = ["phone", "computer", "tablet", "watch", "headphones", "camera", "laptop", "desktop"]
    colors = ["black", "white", "silver", "gold", "blue", "red", "green", "pink"]
    names = ["apple", "samsung", "sony", "lg", "huawei", "xiaomi", "oneplus", "google"]
    
    items = []
    for _ in range(n_items):
        item = [
            random.choice(types),
            random.choice(colors),
            random.choice(names)
        ]
        items.append(item)
    
    return items

def validate_solution():
    """Validate all solutions against test cases"""
    test_cases = generate_test_data()
    
    print("Testing Item Rule Matching Solutions:")
    print("=" * 60)
    
    for i, (items, ruleKey, ruleValue, expected) in enumerate(test_cases, 1):
        result_basic = count_matches_basic(items, ruleKey, ruleValue)
        result_optimized = count_matches_optimized(items, ruleKey, ruleValue)
        
        print(f"Test Case {i}:")
        print(f"  Items: {items[:3]}{'...' if len(items) > 3 else ''}")
        print(f"  Rule: {ruleKey} = {ruleValue}")
        print(f"  Expected: {expected}")
        print(f"  Basic Result: {result_basic}")
        print(f"  Optimized Result: {result_optimized}")
        print(f"  Status: {'✅ PASS' if result_basic == expected == result_optimized else '❌ FAIL'}")
        print()
    
    # Performance test
    print("Performance Test:")
    large_items = generate_large_dataset(100000)
    
    # Test basic solution
    start_time = time.time()
    result_basic = count_matches_basic(large_items, "type", "phone")
    basic_time = time.time() - start_time
    
    # Test optimized solution
    start_time = time.time()
    result_optimized = count_matches_optimized(large_items, "type", "phone")
    optimized_time = time.time() - start_time
    
    # Test preprocessing solution
    start_time = time.time()
    preprocessed = preprocess_items(large_items)
    preprocessing_time = time.time() - start_time
    
    start_time = time.time()
    result_preprocessed = count_matches_preprocessed(preprocessed, "type", "phone")
    lookup_time = time.time() - start_time
    
    print(f"Basic solution: {basic_time:.4f}s")
    print(f"Optimized solution: {optimized_time:.4f}s")
    print(f"Preprocessing: {preprocessing_time:.4f}s")
    print(f"Lookup: {lookup_time:.4f}s")
    print(f"Results match: {'✅' if result_basic == result_optimized == result_preprocessed else '❌'}")
    
    # Batch processing test
    print("\nBatch Processing Test:")
    rules = [("type", "phone"), ("color", "black"), ("name", "apple")]
    start_time = time.time()
    batch_results = batch_count_matches(large_items, rules)
    batch_time = time.time() - start_time
    
    print(f"Batch processing time: {batch_time:.4f}s")
    print(f"Batch results: {batch_results}")

def demonstrate_analytics():
    """Demonstrate analytics capabilities"""
    print("\n" + "="*60)
    print("Analytics Demonstration:")
    
    sample_items = [
        ["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], 
        ["phone", "gold", "iphone"], ["tablet", "blue", "ipad"], 
        ["watch", "gold", "apple"], ["phone", "black", "samsung"]
    ]
    
    analysis = analyze_item_patterns(sample_items)
    
    print("Type distribution:", analysis['type_distribution'])
    print("Color distribution:", analysis['color_distribution'])
    print("Name distribution:", analysis['name_distribution'])
    print("Most common combinations:", dict(list(analysis['combination_distribution'].most_common(3))))

def demonstrate_edge_cases():
    """Demonstrate edge cases and advanced features"""
    print("\n" + "="*60)
    print("Edge Cases Demonstration:")
    
    # Edge case: Empty items
    empty_items = []
    result = count_matches_basic(empty_items, "type", "phone")
    print(f"Empty items: {result}")
    
    # Edge case: Single item
    single_item = [["phone", "blue", "pixel"]]
    result = count_matches_basic(single_item, "type", "phone")
    print(f"Single item: {result}")
    
    # Edge case: All same items
    same_items = [["phone", "blue", "pixel"] for _ in range(5)]
    result = count_matches_basic(same_items, "type", "phone")
    print(f"All same items: {result}")
    
    # Edge case: Very long strings
    long_items = [["a" * 1000, "b" * 1000, "c" * 1000]]
    result = count_matches_basic(long_items, "type", "a" * 1000)
    print(f"Long strings: {result}")

if __name__ == "__main__":
    validate_solution()
    demonstrate_analytics()
    demonstrate_edge_cases()
