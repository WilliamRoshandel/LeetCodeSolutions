class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        for i in range(len(flowerbed)):
            if n == 0:
                return True
            elif flowerbed[i] == 1:
                continue
            elif i == 0:
                if len(flowerbed) == 1 or flowerbed[i+1] == 0:
                    n -= 1
                    flowerbed[i] = 1
            elif i > 0 and i < len(flowerbed) - 1:
                if flowerbed[i-1] == 0 and flowerbed[i+1] == 0:
                    n -= 1
                    flowerbed[i] = 1
            elif i == len(flowerbed) - 1:
                if flowerbed[i-1] == 0:
                    n -= 1
                    flowerbed[i] = 1

        return n == 0
            



