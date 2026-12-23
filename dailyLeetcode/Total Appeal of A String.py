class Solution:
    def appealSum(self, s: str) -> int:
        # complexity O(n)
        n = len(s)
        count = 0

        last = {}

        for i, ch in enumerate(s):
            count += (i-last.get(ch, -1))*(n-i)
            last[ch] = i

        return count

        # complexity O(n**2)
        # n = len(s)
        # count = 0

        # for i in range(n):
        #     for j in range(i, n):
        #         count += len(set(s[i:j+1]))

        # return count
