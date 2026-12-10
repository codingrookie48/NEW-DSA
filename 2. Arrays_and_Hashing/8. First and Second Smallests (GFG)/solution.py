"""
Problem: smallest and 2nd smallest in array ([Platform-ID, e.g., GFG / LC-123])
Topic: [e.g., Arrays & Hashing]
Approach: [1-line summary of your logic]
Time Complexity: O(n)
Space Complexity: O(1)
"""

# Paste your solution code below
class Solution:
    def minAnd2ndMin(self, arr):
        arr.sort() # Sorting them first using inbuilt method

        smallest = arr[0] # taking reference smallest element

        for i in range(1, len(arr)): #starts from 1 as minimum is 1 only
            if arr[i] > smallest:
                sec_smallest = arr[i] #loop doesnt increment for i as after first iteration it is returned
                return [smallest, sec_smallest]

        return [-1]
       