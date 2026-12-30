class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:

        distinct = defaultdict(int)
        for ch in arr:
            distinct[ch] += 1
        for ch in arr:
            if distinct[ch] == 1:
                k -= 1
                if k == 0:
                    return ch
        return ""
