class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = set()
        for old, new in mappings:
            allowed.add((old, new))
        n, m = len(s), len(sub)
        for start in range(n - m + 1):
            ok = True
            for j in range(m):
                a, b = sub[j], s[start + j]
                if a == b:
                    continue
                if (a, b) in allowed:
                    continue
                ok = False
                break
            if ok:
                return True
        return False