class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        left = [1]*n
        right = [1]*n
        for i in range(n - 1):
            if nums[i] <= nums[i + 1]:
                left[i + 1] = left[i] + 1
        for i in range(n - 1, 0, -1):
            if nums[i] >= nums[i - 1]:
                right[i - 1] = right[i] + 1
        ans = 1
        for i in range(n):
            cand = 1
            if i > 0:
                cand = max(cand, left[i - 1] + 1)
            if i < n - 1:
                cand = max(cand, right[i + 1] + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                cand = max(cand, left[i - 1] + right[i + 1] + 1)
            if ans < cand:
                ans = cand
        return ans


nums = [-3,8,-7]
print(Solution().longestSubarray(nums))
