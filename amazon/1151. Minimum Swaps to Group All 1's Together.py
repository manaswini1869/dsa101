class Solution:
    def minSwaps(self, data: list[int]) -> int:

        n = len(data)
        maxcnt = 0
        current = 0
        l = r = 0

        ones = sum(data)
        if ones <= 1:
            return 0

        while r < n:
            current += data[r]
            r += 1

            while r - l > ones:
                current -= data[l]
                l += 1

            maxcnt = max(maxcnt, current)

        return ones - maxcnt


        # # complexity O(n*k)
        # n = len(data)
        # ones = data.count(1)
        # if ones <= 1:
        #     return 0

        # ans = float("inf")
        # l, r = 0, ones
        # while r <= n:
        #     now = data[l:r].count(1)
        #     ans = min(ans, ones - now)
        #     l += 1
        #     r += 1


        # return ans
