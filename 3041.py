class Solution:
    def maxSelectedElements(self, nums: list[int]) -> int:
        n = len(nums)
        nums.sort()
        dp = {}
        for x in nums:
            dp[x + 1] = dp.get(x, 0) + 1
            dp[x] = dp.get(x - 1, 0) + 1
        return max(dp.values())


nums = [8,10,6,12,9,12,2,3,13,19,11,18,10,16]
print(Solution().maxSelectedElements(nums))