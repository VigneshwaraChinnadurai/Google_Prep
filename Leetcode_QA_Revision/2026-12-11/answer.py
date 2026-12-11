class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        prefix = [0] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                j += 1
                prefix[i + 1] = prefix[i] + 1
            else:
                prefix[i + 1] = prefix[i]
        suffix = [0] * (n + 1)
        k = m - 1
        for i in range(n - 1, -1, -1):
            while k >= 0 and t[k] != s[i]:
                k -= 1
            if k >= 0:
                k -= 1
                suffix[i] = suffix[i + 1] + 1
            else:
                suffix[i] = suffix[i + 1]
        if prefix[n] == n:
            return True
        for i in range(n):
            if prefix[i] + suffix[i + 1] >= n - 1:
                left_pos = prefix[i]
                right_needed = suffix[i + 1]
                if left_pos + right_needed < m:
                    return True
        return False