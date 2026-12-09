class Solution(object):
    def convertToBase7(self, num):
        """
        :type num: int
        :rtype: str
        """
        if num == 0:
            return "0"

        is_negative = num < 0
        num = abs(num)
        new = ""

        while num != 0:
            div = num % 7  # Get the remainder (current digit in base 7)
            num = num // 7  # Update the number
            new = str(div) + new  # Add the digit to the left (build the number)

        if is_negative:
            new = "-" + new

        return new
