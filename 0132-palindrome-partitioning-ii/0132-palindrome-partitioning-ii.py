class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)

        # Store whether s[i:j+1] is a palindrome
        palindrome = [[False] * n for _ in range(n)]

        # DP array: minimum cuts required for s[0:i+1]
        dp = [0] * n

        for i in range(n):
            min_cuts = i

            for j in range(i + 1):
                if s[j] == s[i] and (i - j <= 2 or palindrome[j + 1][i - 1]):
                    palindrome[j][i] = True

                    if j == 0:
                        min_cuts = 0
                    else:
                        min_cuts = min(min_cuts, dp[j - 1] + 1)

            dp[i] = min_cuts

        return dp[n - 1]