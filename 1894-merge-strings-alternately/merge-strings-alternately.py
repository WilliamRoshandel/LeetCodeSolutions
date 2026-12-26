class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        result = []
        index = 0

        for i in range(min(len(word1), len(word2))):
            result.append(word1[i])
            result.append(word2[i])
            index = i
    
        result.extend(word1[index+1:])
        result.extend(word2[index+1:])

        return ''.join(result)