class Solution(object):
    def isPowerOfTwo(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False  # Powers of two are positive

        while n % 2 == 0:
            n //= 2  # Divide by 2 iteratively if n is even

        return n == 1  # If n reduces to 1, it's a power of two
