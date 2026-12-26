class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        result = []

        for bulb in bulbs:
            if bulb in result:
                result.remove(bulb)
            else:
                result.append(bulb)
        
        return sorted(result)
