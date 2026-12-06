class Solution:
    def minimumSumSubarray(self, nums: list[int], l: int, r: int) -> int:
        n = len(nums)
        pref = [0]
        for x in nums:
            pref.append(pref[-1] + x)
        mpss = -1
        for size in range(l, r+1):
            for i in range(n - size + 1):
                suma = pref[size + i] - pref[i]
                if (suma > 0 and mpss == -1) or (suma > 0 and mpss > suma):
                    mpss = suma
        return mpss

nums = [1, 2, 3, 4]
l, r = 2, 4
print(Solution().minimumSumSubarray(nums, l, r))