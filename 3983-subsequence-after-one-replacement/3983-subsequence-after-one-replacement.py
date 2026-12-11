class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        i = j = 0

        for ch in t:
            if j < n and s[j] == ch:
                j += 1

            j = max(j, min(i + 1, n))

            if i < n and s[i] == ch:
                i += 1

            if j == n:
                return True

        return j == n