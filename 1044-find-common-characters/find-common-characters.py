class Solution(object):
    def commonChars(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """
        count = Counter(words[0])

        for word in words:
            curr_count = Counter(word)
            for c in count:
                count[c] = min(count[c], curr_count[c])
        
        result = []
        for c in count:
            for i in range(count[c]):
                result.append(c)
        return result    
