class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        result = []

        for bulb in bulbs:
            if bulb not in result:
                result.append(bulb)
            else:
                result.remove(bulb)
        
        return sorted(result)
