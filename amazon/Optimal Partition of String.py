class Solution:
    def partitionString(self, s: str) -> int:

        n = len(s)
        partitions = 1
        seen = set()

        for ch in s:
            if ch in seen:
                partitions += 1
                seen.clear()
            seen.add(ch)
        return partitions

        # i = 0
        # while i < n:
        #     curr = set(s[i])
        #     for j in range(i+1, n):
        #         if s[j] in curr:
        #             break
        #         curr.add(s[j])
        #     partitions += 1
        #     i += len(curr)
        # return partitions
