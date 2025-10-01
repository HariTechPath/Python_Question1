"""
PROBLEM 1: FRUIT SALES ANALYSIS - FIRST AND LAST SOLD ITEM DIFFERENCE

Problem Statement:
You are given a fruit sales table with the following schema:
- sold_date: timestamp of when the fruit was sold
- name: name of the fruit (apple, orange, banana, etc.)
- count: number of fruits sold

Write a SQL query to get the difference between the first thing sold and last thing sold on each day.
The difference should be calculated as: (count of last item sold) - (count of first item sold)

Requirements:
1. Group results by date (ignore time component)
2. For each date, identify the first and last items sold based on sold_date timestamp
3. Calculate the difference between their counts
4. Handle cases where only one item is sold on a day (difference = 0)
5. Order results by date

Sample Input Data:
sold_date               | name    | count
2022-01-01 08:00:00    | apple   | 5
2022-01-01 09:00:00    | apple   | 5
2022-01-01 23:18:00    | orange  | 5
2022-01-01 23:19:00    | orange  | 10
2022-01-02 17:18:00    | apple   | 10
2022-01-02 18:17:00    | apple   | 10
2022-01-02 20:18:00    | orange  | 7
2022-01-02 20:18:00    | banana  | 8
2022-01-02 20:19:00    | banana  | 9

Expected Output:
date        | first_sold | last_sold | diff
2022-01-01  | apple      | orange    | 5
2022-01-02  | apple      | banana    | -1

Constraints:
- 1 <= number of records <= 1,000,000
- sold_date is in valid timestamp format
- fruit names are case-sensitive strings
- count is a positive integer
- Multiple items can be sold at the same timestamp (use name as tiebreaker)

Test Cases:

Test Case 1 (Easy): Basic functionality
Input: Single day with multiple items
Expected: Correct first/last identification and difference calculation

Test Case 2 (Easy): Same timestamp handling
Input: Multiple items sold at same time
Expected: Proper tiebreaking using name alphabetically

Test Case 3 (Easy): Single item per day
Input: Only one item sold per day
Expected: Difference = 0 for all days

Test Case 4 (Easy): Same item first and last
Input: Same fruit sold throughout the day
Expected: Difference = 0

Test Case 5 (Medium): Large dataset performance
Input: 100,000 records across 365 days
Expected: Query completes within 5 seconds

Test Case 6 (Medium): Edge case timestamps
Input: Items sold at 23:59:59 and 00:00:00 of consecutive days
Expected: Proper date grouping

Test Case 7 (Medium): Case sensitivity
Input: Mixed case fruit names (Apple, apple, APPLE)
Expected: Treats as different fruits

Test Case 8 (Hard): Leap year handling
Input: Data spanning leap year (Feb 29)
Expected: Correct date grouping

Test Case 9 (Hard): Timezone considerations
Input: Records with different timezone indicators
Expected: Proper timestamp parsing and grouping

Test Case 10 (Extremely Hard): Massive dataset with null values
Input: 1,000,000 records with 10% null sold_date values, mixed data types
Expected: Robust handling of edge cases, proper error management
"""

# SOLUTION
import pandas as pd
from datetime import datetime
import sqlite3

def create_sample_data():
    """Create sample data for testing"""
    data = [
        ('2022-01-01 08:00:00', 'apple', 5),
        ('2022-01-01 09:00:00', 'apple', 5),
        ('2022-01-01 23:18:00', 'orange', 5),
        ('2022-01-01 23:19:00', 'orange', 10),
        ('2022-01-02 17:18:00', 'apple', 10),
        ('2022-01-02 18:17:00', 'apple', 10),
        ('2022-01-02 20:18:00', 'orange', 7),
        ('2022-01-02 20:18:00', 'banana', 8),
        ('2022-01-02 20:19:00', 'banana', 9)
    ]
    
    df = pd.DataFrame(data, columns=['sold_date', 'name', 'count'])
    df['sold_date'] = pd.to_datetime(df['sold_date'])
    return df

def solution_sql():
    """
    SQL Solution for the fruit sales analysis problem
    """
    sql_query = """
    WITH daily_sales AS (
        SELECT 
            DATE(sold_date) as date,
            sold_date,
            name,
            count,
            ROW_NUMBER() OVER (
                PARTITION BY DATE(sold_date) 
                ORDER BY sold_date ASC, name ASC
            ) as first_rank,
            ROW_NUMBER() OVER (
                PARTITION BY DATE(sold_date) 
                ORDER BY sold_date DESC, name DESC
            ) as last_rank
        FROM fruit_sales
    ),
    first_items AS (
        SELECT date, name as first_sold, count as first_count
        FROM daily_sales
        WHERE first_rank = 1
    ),
    last_items AS (
        SELECT date, name as last_sold, count as last_count
        FROM daily_sales
        WHERE last_rank = 1
    )
    SELECT 
        f.date,
        f.first_sold,
        l.last_sold,
        (l.last_count - f.first_count) as diff
    FROM first_items f
    JOIN last_items l ON f.date = l.date
    ORDER BY f.date;
    """
    return sql_query

def solution_pandas():
    """
    Pandas Solution for the fruit sales analysis problem
    """
    def analyze_fruit_sales(df):
        # Convert sold_date to datetime if not already
        df['sold_date'] = pd.to_datetime(df['sold_date'])
        
        # Add date column (without time)
        df['date'] = df['sold_date'].dt.date
        
        # Group by date and find first and last items
        result = []
        
        for date, group in df.groupby('date'):
            # Sort by sold_date and name for consistent ordering
            group_sorted = group.sort_values(['sold_date', 'name'])
            
            first_item = group_sorted.iloc[0]
            last_item = group_sorted.iloc[-1]
            
            diff = last_item['count'] - first_item['count']
            
            result.append({
                'date': date,
                'first_sold': first_item['name'],
                'last_sold': last_item['name'],
                'diff': diff
            })
        
        return pd.DataFrame(result)

def validate_solution():
    """Validate the solution with test cases"""
    # Create sample data
    df = create_sample_data()
    
    # Test the pandas solution
    result = solution_pandas()
    result_df = analyze_fruit_sales(df)
    
    print("Sample Result:")
    print(result_df)
    
    # Expected results
    expected = pd.DataFrame([
        {'date': pd.Timestamp('2022-01-01').date(), 'first_sold': 'apple', 'last_sold': 'orange', 'diff': 5},
        {'date': pd.Timestamp('2022-01-02').date(), 'first_sold': 'apple', 'last_sold': 'banana', 'diff': -1}
    ])
    
    print("\nExpected Result:")
    print(expected)
    
    # Validate
    assert len(result_df) == len(expected), "Number of rows mismatch"
    assert result_df.iloc[0]['diff'] == 5, "First row diff incorrect"
    assert result_df.iloc[1]['diff'] == -1, "Second row diff incorrect"
    
    print("\n✅ All basic test cases passed!")

if __name__ == "__main__":
    validate_solution()
