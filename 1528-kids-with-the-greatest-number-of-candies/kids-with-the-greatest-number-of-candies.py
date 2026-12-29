class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):

        result = []
        for c in candies:
            result.append(c + extraCandies >= max(candies))
        return result
        