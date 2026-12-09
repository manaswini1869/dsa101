class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        n, m = len(s), len(sub)
        if m > n:
            return False

        allowed = set()
        for old, new in mappings:
            allowed.add((old, new))

        for start in range(n-m+1):
            ok = True
            for k in range(m):
                a, b = sub[k], s[start+k]
                if a != b and (a, b) not in allowed:
                    ok = False
                    break
            if ok:
                return True
        return False
