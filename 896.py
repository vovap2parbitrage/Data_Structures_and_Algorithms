# class Solution:
#     def isMonotonic(self, nums: list[int]) -> bool:
#         n = len(nums)
#         if n == 1:
#             return True
#         prev = 0
#         for i in range(n - 1):
#             if nums[i] < nums[i + 1] and prev == 2:
#                 return False
#             elif nums[i] < nums[i + 1]:
#                 prev = 1
#             if nums[i] > nums[i + 1] and prev == 1:
#                 return False
#             elif nums[i] > nums[i + 1]:
#                 prev = 2
#         return True


class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        inc = dec = True
        for i in range(len(nums) - 1):
            if nums[i + 1] > nums[i]: dec = False
            if nums[i + 1] < nums[i]: inc = False
        return inc or dec


nums = [1, 0, 1]
print(Solution().isMonotonic(nums))