class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        rows, cols = len(s), len(p)
        dp = [[False] * (cols + 1) for _ in range(rows + 1)]
        dp[rows][cols] = True

        for j in range(cols - 2, -1, -1):
            if p[j + 1] == "*":
                dp[rows][j] = dp[rows][j + 2]

        for i in range(rows - 1, -1, -1):
            for j in range(cols - 1, -1, -1):
                match = p[j] == s[i] or p[j] == "."
                if j + 1 < cols and p[j + 1] == "*":
                    dp[i][j] = dp[i][j + 2] or (match and dp[i + 1][j])
                elif match:
                    dp[i][j] = dp[i + 1][j + 1]

        return dp[0][0]
