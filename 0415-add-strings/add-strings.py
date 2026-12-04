class Solution(object):
    def addStrings(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        j = len(num2) - 1
        i = len(num1) - 1
        result = []
        carry = 0

        while i >= 0 or j >= 0 or carry:
            int1 = ord(num1[i]) - ord('0') if i >= 0 else 0
            int2 = ord(num2[j]) - ord('0') if j >= 0 else 0

            tot = int1 + int2 + carry
            carry = tot // 10
            result.append(chr((tot % 10) + ord('0')))

            i -= 1
            j -= 1
        return ''.join(result[::-1])

