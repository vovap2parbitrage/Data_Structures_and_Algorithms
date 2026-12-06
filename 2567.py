class Solution:
    def minimizeSum(self, nums: list[int]) -> int:
        nums.sort()
        return min([nums[-1] - nums[2], nums[-3] - nums[0], nums[-2] - nums[1]])


# from math import inf


# class Solution:
#     def minimizeSum(self, nums: list[int]) -> int:
#         mins = [inf, inf, inf]
#         maxes = [0, 0, 0]
#         for el in nums:
#             if any(el < mel for mel in mins):
#                 maxim = max(mins)
#                 for i in range(3):
#                     if maxim == mins[i]:
#                         mins[i] = el
#                         break
#             if any(el > mel for mel in maxes):
#                 minim = min(maxes)
#                 for i in range(3):
#                     if minim == maxes[i]:
#                         maxes[i] = el
#                         break
#         maxes.sort(key=lambda x: x)
#         mins.sort(key=lambda x: x)
#         return min(maxes[2] - mins[2], maxes[1] - mins[1], maxes[0] - mins[0])


nums = [1, 4, 7, 8, 5]
print(Solution().minimizeSum(nums))