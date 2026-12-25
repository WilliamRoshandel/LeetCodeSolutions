class Solution(object):
    def firstStableIndex(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        for i in range(len(nums)):
            currStability = max(nums[:i+1]) - min(nums[i:])
            if currStability <= k:
                return i
        return -1

