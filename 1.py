class Solution:

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        l, r = 0, (len(nums) - 1)
        nums = sorted(enumerate(nums), key=lambda t: t[1])
        
        while l < r:
            suma = nums[l][1] + nums[r][1]
            if suma == target:
                return [nums[l][0], nums[r][0]]
            elif suma > target:
                r -= 1
            else:
                l += 1

nums = [3, 2, 4]
print(Solution().twoSum(nums, 6))