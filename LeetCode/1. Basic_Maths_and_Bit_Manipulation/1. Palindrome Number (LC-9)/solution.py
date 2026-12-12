"""
Author:Rakshit Shrivastava
Problem: Palindrome Number (LC-9)
Approach: Reverse half of the integer (or string comparison)
Time Complexity: O(log10(n))
Space Complexity: O(1)
"""
Code:
class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        original = x
        rev = 0

        while x > 0:
            id = x % 10
            rev = rev * 10 + id #Reversing the number 
            x = x // 10  #doing floor division of number to reduce it

        if original == rev: #checking if number matches reversed
            return True

        return False
        