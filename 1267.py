class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        rowCounter, colCounter = [0]*n, [0]*m
        counter = 0
        for i in range(n):
            for j in range (m):
                if grid[i][j] == 1:
                    rowCounter[i] += 1
                    colCounter[j] += 1
        for i in range(n):
            for j in range (m):
                if grid[i][j] == 1 and (rowCounter[i] > 1 or colCounter[j] > 1):
                    counter += 1
        return counter


serv_map = [[1, 0], [0, 1]]
print(Solution().countServers(serv_map))