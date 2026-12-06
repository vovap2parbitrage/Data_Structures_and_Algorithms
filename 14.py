class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # if all(w == "" for w in strs): return ""
        pref = ""
        min_l = min([len(w) for w in strs])
        i = 0
        while i < min_l:
            rem = None
            for j in range(len(strs)):
                if j == 0: rem = strs[j][i]
                if strs[j][i] != rem:
                    return pref
            pref += strs[0][i]
            i += 1
        return pref

strs = ["", "a"]
print(Solution().longestCommonPrefix(strs))