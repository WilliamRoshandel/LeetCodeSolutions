class Solution(object):
    def getLucky(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        count = 0
        digits = []
        #result = 0

        for i in range(len(s)):
            num = ord(s[i]) - ord('a') + 1
            digits.append(num)

        digits = ''.join(map(str, digits))
        while count < k:
            result = 0
            for digit in digits:
                temp = int(digit)
                result += temp
            
            count += 1
            digits = str(result)

        return result


