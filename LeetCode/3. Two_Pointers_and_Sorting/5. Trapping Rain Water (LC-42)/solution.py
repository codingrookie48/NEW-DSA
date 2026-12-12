"""
Problem: Trapping Rain Water (LC-42)
Topic: Two Pointers & Sorting
Approach: Converging two pointers tracking left_max and right_max to compute trapped water per bar in one pass
Time Complexity: O(n)
Space Complexity: O(1)
"""
class Solution:
    def trap(self, height):

        # Two pointers: one at the beginning, one at the end
        left = 0
        right = len(height) - 1

        # Store the maximum height encountered from each side
        leftMax = 0
        rightMax = 0

        # Total water trapped
        water = 0

        # Continue until the two pointers meet
        while left < right:

            # If left wall is shorter than right wall
            if height[left] < height[right]:

                # If current wall is taller than our previous left maximum
                if height[left] >= leftMax:
                    leftMax = height[left]

                # Otherwise, water can be trapped here
                else:
                    water += leftMax - height[left]

                # Move left pointer forward
                left += 1

            else:

                # If current right wall is taller than previous right maximum
                if height[right] >= rightMax:
                    rightMax = height[right]

                # Otherwise, water can be trapped here
                else:
                    water += rightMax - height[right]

                # Move right pointer backward
                right -= 1

        # Return total trapped water
        return water
#very hard problem.have to study it again FOR SURE LC 42