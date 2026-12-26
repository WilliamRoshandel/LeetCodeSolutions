class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ans = []
        ans.extend(nums[0:])
        ans.extend(nums[0:])
        return ans