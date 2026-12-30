class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        vowels = 'aeiouAEIOU'
        vowelBank = []

        for i in range(len(s)):
            if s[i] in vowels:
                vowelBank.append(s[i])

        vowelBank = vowelBank[::-1]
        s = list(s)
        x = 0

        for i in range(len(s)):
            if s[i] in vowels:
                s[i] = vowelBank[x]
                x += 1
        
        return ''.join(s)