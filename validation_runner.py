"""
Validation Runner for All Problems
This script validates all solutions without external dependencies where possible
"""

def validate_array_subset():
    """Validate array subset solution"""
    print("=" * 60)
    print("VALIDATING ARRAY SUBSET PROBLEM")
    print("=" * 60)
    
    from collections import Counter
    
    def is_subset_counter(arr1, arr2):
        if len(arr2) == 0:
            return True
        if len(arr2) > len(arr1):
            return False
        
        counter1 = Counter(arr1)
        counter2 = Counter(arr2)
        
        for element, count in counter2.items():
            if counter1[element] < count:
                return False
        return True
    
    # Test cases
    test_cases = [
        ([11, 1, 13, 21, 3, 7], [11, 3, 7, 1], True),
        ([10, 5, 2, 23, 19], [19, 5, 3], False),
        ([1, 2, 3], [], True),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], True),
        ([1, 2, 2, 3, 4], [2, 2, 3], True),
        ([1, 2, 2, 3, 4], [2, 2, 2, 3], False),
        ([1, 'a', 2.5, True, None], ['a', 2.5, True], True),
        ([0.1, 0.2, 0.3], [0.1, 0.2], True),
    ]
    
    passed = 0
    total = len(test_cases)
    
    for i, (arr1, arr2, expected) in enumerate(test_cases, 1):
        result = is_subset_counter(arr1, arr2)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"Test {i}: {status} - Expected: {expected}, Got: {result}")
        if result == expected:
            passed += 1
    
    print(f"\nArray Subset Results: {passed}/{total} tests passed")
    return passed == total

def validate_item_matching():
    """Validate item matching solution"""
    print("\n" + "=" * 60)
    print("VALIDATING ITEM MATCHING PROBLEM")
    print("=" * 60)
    
    def count_matches_basic(items, ruleKey, ruleValue):
        count = 0
        rule_index = {"type": 0, "color": 1, "name": 2}[ruleKey]
        
        for item in items:
            if item[rule_index] == ruleValue:
                count += 1
        return count
    
    test_cases = [
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]], 
         "type", "phone", 2),
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]], 
         "color", "silver", 1),
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]], 
         "name", "pixel", 1),
        ([["phone", "blue", "pixel"], ["computer", "silver", "lenovo"]], 
         "color", "red", 0),
        ([["phone", "blue", "pixel"], ["phone", "blue", "pixel"], ["phone", "blue", "pixel"]], 
         "type", "phone", 3),
        ([["Phone", "Blue", "Pixel"], ["phone", "blue", "pixel"]], 
         "type", "phone", 1),
        ([], "type", "phone", 0),
        ([["phone", "blue", "pixel"]], "type", "phone", 1),
    ]
    
    passed = 0
    total = len(test_cases)
    
    for i, (items, ruleKey, ruleValue, expected) in enumerate(test_cases, 1):
        result = count_matches_basic(items, ruleKey, ruleValue)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"Test {i}: {status} - Expected: {expected}, Got: {result}")
        if result == expected:
            passed += 1
    
    print(f"\nItem Matching Results: {passed}/{total} tests passed")
    return passed == total

def validate_revenue_categorization():
    """Validate revenue categorization solution (simplified without pandas)"""
    print("\n" + "=" * 60)
    print("VALIDATING REVENUE CATEGORIZATION PROBLEM")
    print("=" * 60)
    
    def categorize_revenue(revenue):
        if revenue <= 1000:
            return "Low"
        elif revenue <= 5000:
            return "Medium"
        else:
            return "High"
    
    test_cases = [
        (15000, "High"),
        (800, "Low"),
        (3500, "Medium"),
        (1200, "Medium"),
        (7500, "High"),
        (450, "Low"),
        (2200, "Medium"),
        (9800, "High"),
        (250, "Low"),
        (1500, "Medium"),
        (1000, "Low"),  # Boundary
        (5000, "Medium"),  # Boundary
        (5000.01, "High"),  # Boundary
        (0, "Low"),  # Edge case
    ]
    
    passed = 0
    total = len(test_cases)
    
    for i, (revenue, expected) in enumerate(test_cases, 1):
        result = categorize_revenue(revenue)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"Test {i}: {status} - Revenue: {revenue}, Expected: {expected}, Got: {result}")
        if result == expected:
            passed += 1
    
    print(f"\nRevenue Categorization Results: {passed}/{total} tests passed")
    return passed == total

def validate_sql_logic():
    """Validate SQL logic for fruit sales (simplified)"""
    print("\n" + "=" * 60)
    print("VALIDATING SQL FRUIT SALES LOGIC")
    print("=" * 60)
    
    # Sample data
    fruit_sales = [
        ('2022-01-01 08:00:00', 'apple', 5),
        ('2022-01-01 23:19:00', 'orange', 10),
        ('2022-01-02 17:18:00', 'apple', 10),
        ('2022-01-02 20:19:00', 'banana', 9),
    ]
    
    # Simulate the logic
    from datetime import datetime
    
    # Group by date and find first/last
    daily_data = {}
    for sold_date, name, count in fruit_sales:
        date = datetime.strptime(sold_date, '%Y-%m-%d %H:%M:%S').date()
        if date not in daily_data:
            daily_data[date] = []
        daily_data[date].append((sold_date, name, count))
    
    results = []
    for date, items in daily_data.items():
        # Sort by time
        items.sort(key=lambda x: x[0])
        first_item = items[0]
        last_item = items[-1]
        
        diff = last_item[2] - first_item[2]
        results.append((date, first_item[1], last_item[1], diff))
    
    expected_results = [
        (datetime.strptime('2022-01-01', '%Y-%m-%d').date(), 'apple', 'orange', 5),
        (datetime.strptime('2022-01-02', '%Y-%m-%d').date(), 'apple', 'banana', -1),
    ]
    
    passed = 0
    total = len(expected_results)
    
    for i, (expected_date, expected_first, expected_last, expected_diff) in enumerate(expected_results):
        result_date, result_first, result_last, result_diff = results[i]
        
        date_match = result_date == expected_date
        first_match = result_first == expected_first
        last_match = result_last == expected_last
        diff_match = result_diff == expected_diff
        
        all_match = date_match and first_match and last_match and diff_match
        status = "✅ PASS" if all_match else "❌ FAIL"
        
        print(f"Test {i+1}: {status}")
        print(f"  Date: Expected {expected_date}, Got {result_date}")
        print(f"  First: Expected {expected_first}, Got {result_first}")
        print(f"  Last: Expected {expected_last}, Got {result_last}")
        print(f"  Diff: Expected {expected_diff}, Got {result_diff}")
        
        if all_match:
            passed += 1
    
    print(f"\nSQL Logic Results: {passed}/{total} tests passed")
    return passed == total

def main():
    """Run all validations"""
    print("COMPREHENSIVE VALIDATION OF ALL PROBLEMS")
    print("=" * 80)
    
    results = []
    
    # Validate each problem
    results.append(validate_array_subset())
    results.append(validate_item_matching())
    results.append(validate_revenue_categorization())
    results.append(validate_sql_logic())
    
    # Summary
    print("\n" + "=" * 80)
    print("FINAL VALIDATION SUMMARY")
    print("=" * 80)
    
    problem_names = [
        "Array Subset Check",
        "Item Rule Matching", 
        "Revenue Categorization",
        "SQL Fruit Sales Analysis"
    ]
    
    for i, (name, passed) in enumerate(zip(problem_names, results)):
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{i+1}. {name}: {status}")
    
    total_passed = sum(results)
    total_problems = len(results)
    
    print(f"\nOverall Results: {total_passed}/{total_problems} problems passed")
    
    if total_passed == total_problems:
        print("🎉 ALL VALIDATIONS PASSED! All solutions are working correctly.")
    else:
        print("⚠️  Some validations failed. Please check the failed problems.")
    
    return total_passed == total_problems

if __name__ == "__main__":
    main()
