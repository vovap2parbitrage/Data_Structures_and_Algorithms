from itertools import batched


class Solution:
    def minChanges(self, s: str) -> int:
        return sum(1 if a != b else 0 for a, b in batched(s, 2))


# class Solution:
#     def minChanges(self, s: str) -> int:
#         counter = 0
#         i = 0
#         for i in range(0, len(s) - 1, 2):
#             if s[i] != s[i+1]:
#                 counter += 1
#         return counter

s = "1001"
print(Solution().minChanges(s))