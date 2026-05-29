class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        rows, cols = len(s), len(p)
        dp = [[False] * (cols + 1) for _ in range(rows + 1)]
        dp[rows][cols] = True

        for j in range(cols - 1, -1, -1):
            if p[j] == "*":
                dp[rows][j] = dp[rows][j + 1]

        for i in range(rows - 1, -1, -1):
            for j in range(cols - 1, -1, -1):
                if p[j] == "*":
                    dp[i][j] = dp[i][j + 1] or dp[i + 1][j]
                elif p[j] == "?" or p[j] == s[i]:
                    dp[i][j] = dp[i + 1][j + 1]

        return dp[0][0]
