class Solution:
    def kthFactor(self, n: int, k: int) -> int:

        # i = 1
        # while k and i <= n:
        #     if n % i == 0:
        #         k -= 1
        #     i += 1
        # if k:
        #     return -1
        # return i-1


        count = 0
        for i in range(1, n+1):
            if n % i == 0:
                count += 1
            if count == k:
                return i
        return -1
