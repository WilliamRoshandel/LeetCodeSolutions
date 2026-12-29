class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):

        result = []
        maxCandies = max(candies)

        for c in candies:
            if c + extraCandies >= maxCandies:
                result.append(True)
            else:
                result.append(False)

        return result
        