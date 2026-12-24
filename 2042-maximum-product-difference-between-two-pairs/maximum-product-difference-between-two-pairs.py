class Solution(object):
    def maxProductDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        w, y, x, z = 0, 0, 0, 0

        nums = sorted(nums)
        w, y, x, z= nums[0], nums[1], nums[-1], nums[-2]

        maxDiff = (x * z) - (w * y)

        return maxDiff