"""
Problem: Rotate Array (LC-189)
Topic: Arrays & Hashing
Approach: Normalize k = k % n, then reverse the whole array, the first k elements, and the remaining n - k elements in-place
Time Complexity: O(n)
Space Complexity: O(1)
"""
Code 1:By string Slicing
class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        if k<0:
            return # condition for k be non negative
        
        else:
            k=k%n # to determine total number of rotations before arrray is repeated
            nums[:]=nums[n-k:]+nums[:n-k] # by slicing method
            return nums
     

 Code 2:Without slicing
def reversal(nums,left,right):
    n=len(nums)
    while left<right:
        nums[left],nums[right]=nums[right],nums[left] #Applied reversing of array logic by considering 2 pointers
        left+=1
        right+=1

    reverse(n-k,n-1) #reversing from n-k to end
    reverse(0,n-k-1) #reversing from starting to position before n-k
    reverse(n-1) #finally reversing whole array hence mirroring the before 2 reverses
    