# Spiral Matrix (LC-54) (LC) - LeetCode
# Link: https://leetcode.com/problems/spiral-matrix/
TC-O(RXC)
SC-O(1)
code:
class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        if not matrix or not matrix[0]:
            return []

        res = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            # Top row: left -> right
            for i in range(left, right + 1):
                res.append(matrix[top][i])
            top += 1

            # Right col: top -> bottom
            for i in range(top, bottom + 1):
                res.append(matrix[i][right])
            right -= 1

            # Bottom row: right -> left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    res.append(matrix[bottom][i])
                bottom -= 1

            # Left col: bottom -> top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    res.append(matrix[i][left])
                left += 1

        return res
        #difficult need to understand again
        #classify as hard problem
        