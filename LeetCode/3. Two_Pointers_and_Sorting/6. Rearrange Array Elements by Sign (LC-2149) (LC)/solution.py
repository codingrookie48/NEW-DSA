solution TC-O(N)
space complexity-O(1)
class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        result = [0] * n #taking a 0 array for storing values

        pos_index = 0 #allocating positive and negative index separately 
        neg_index = 1

        for i in range(n):
            if nums[i] > 0:
                result[pos_index] = nums[i]
                pos_index += 2 # arrangement occurs at gap of 2 as we make different positive and negative arrays
            else:
                result[neg_index] = nums[i]
                neg_index += 2

        return result
