from math import inf


class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)

        def semiPalidromeCounter(i, j):
            best = inf
            L = j - i + 1
            for d in range(1, L):
                if L % d:
                    continue
                counter = 0
                for r in range(d):
                    lo = i + r
                    hi = i + r + (L // d - 1) * d
                    while lo < hi:
                        if s[lo] != s[hi]:
                            counter += 1
                        lo += d
                        hi -= d
                best = min(best, counter)
            return best

        cost = [[inf] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                cost[i][j] = semiPalidromeCounter(i, j)

        dp = [[inf] * (n + 1) for _ in range(k + 1)]
        dp[0][0] = 0
        for p in range(1, k + 1):
            for j in range(1, n + 1):
                dp[p][j] = min(dp[p - 1][i] + cost[i][j - 1] for i in range(j))
        return dp[k][n]


print(Solution().minimumChanges("abcac", 2))
