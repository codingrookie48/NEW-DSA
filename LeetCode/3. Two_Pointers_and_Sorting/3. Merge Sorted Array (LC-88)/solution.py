class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """

        result = []    
        i, j = 0, 0

        while i < m and j < n:
            if nums1[i] <= nums2[j]:   # if values are same consider first array only 
                result.append(nums1[i])
                i += 1
            else:
                result.append(nums2[j])
                j += 1

        while i < m:
            result.append(nums1[i]) # remaining values which are not compared goes to result same for nums 2
            i += 1

        while j < n:
            result.append(nums2[j])
            j += 1

        nums1[:] = result
        