class Solution:
    def countPyramids(self, grid):
        m, n = len(grid), len(grid[0])

        def count(g):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            for i in range(m):
                for j in range(n):
                    if g[i][j] == 1:
                        if i == 0:
                            dp[i][j] = 1
                        else:
                            left = dp[i-1][j-1] if j > 0 else 0
                            mid = dp[i-1][j]
                            right = dp[i-1][j+1] if j < n-1 else 0

                            dp[i][j] = 1 + min(left, mid, right)

                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])