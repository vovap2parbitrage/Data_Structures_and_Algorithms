class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        i, j = 0, 0
        max_s = 0
        symbs = {}
        while i < n and j < n:
            symbs[s[j]] = symbs.get(s[j], 0) + 1
            while symbs[s[j]] == 2:
                symbs[s[i]] -= 1
                i += 1

            max_s = max(max_s,  j - i + 1)
            j += 1
        return max_s
            

s = "bbbbbb"
print(Solution().lengthOfLongestSubstring(s))
