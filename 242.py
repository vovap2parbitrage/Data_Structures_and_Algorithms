# from collections import Counter

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         return Counter(s) == Counter(t)


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        n = len(s)
        count = {}
        for sc, tc in zip(s, t):
            count[sc] = count.get(sc, 0) + 1
            count[tc] = count.get(tc, 0) - 1
        if all(c == 0 for c in count.values()):
            return True
        return False


s = "anagram"
t = "nagaram"
print(Solution().isAnagram(s, t))
