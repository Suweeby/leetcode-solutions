class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        # Start from the end of the list
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            # If digit is 9, set it to 0 and carry over
            digits[i] = 0

        # If all digits were 9, we need an extra 1 at the beginning
        return [1] + digits
