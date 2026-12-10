class Solution(object):
    def isPowerOfTwo(self, n):
        """
        :type n: int
        :rtype: bool
        """

        if n == 1:
            return True # 1 is power of 2 

        if n <= 0 or n % 2 != 0:  #whatever variable is power of 2 always gives remainder 0.We use extraction of bits here
            return False

        return self.isPowerOfTwo(n // 2)
        