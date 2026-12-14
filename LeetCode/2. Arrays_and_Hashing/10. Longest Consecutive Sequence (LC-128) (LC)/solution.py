# Longest Consecutive Sequence (LC-128) (LC) - LeetCode
# Link: https://leetcode.com/problems/longest-consecutive-sequence/
tc-0(N)
sc-O(1)
solution
class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        my_set = set(nums) # solving by making a set 
        longest = 0

        for num in my_set:
            if num - 1 not in my_set:
                x = num # putting values of array in a set and then iterating froms start
                count = 1# if sequence is consecutive we will stay on first element only and not move ahead otherwise we can move ti the next element and match.if number sequence is not consecutive we set count =1
                while x + 1 in my_set: 
                    count += 1
                    x += 1
                longest = max(longest, count) #finding max value

        return longest
    
        
