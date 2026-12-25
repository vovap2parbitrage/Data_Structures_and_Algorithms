# class Solution:
#     def containsDuplicate(self, nums: list[int]) -> bool:
#         n = len(nums)
#         dic = {}
#         for i in range(n):
#             if int(dic.get(nums[i], n)) == n:
#                 dic[nums[i]] = i
#             else:
#                 return True
#         return False


# class Solution:
#     def containsDuplicate(self, nums: list[int]) -> bool:
#         n = len(nums)
#         s = set()
#         for i in range(n):
#             if nums[i] in s:
#                 return True
#             s.add(nums[i])
#         return False


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums)) != len(nums)


nums = [1, 2, 1]
print(Solution().containsDuplicate(nums))
