class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # prefix[i]: max chars of s[0:i] that can be matched greedily in t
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

        # suffix[i]: max chars of s[i:n] that can be matched greedily from the end of t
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

        # Zero replacements
        if prefix[n] == n:
            return True

        # One replacement at position i: match prefix of length prefix[i]
        # and suffix of length suffix[i+1], need a spare char in t between them.
        for i in range(n):
            left_matched = prefix[i]
            right_matched = suffix[i + 1]
            if left_matched + right_matched >= n - 1:
                # left part consumes t[0 .. left_matched-1]
                # right part consumes t[m - right_matched .. m-1]
                # need at least one position between them for the replaced char
                if left_matched + right_matched < m:
                    return True

        return False