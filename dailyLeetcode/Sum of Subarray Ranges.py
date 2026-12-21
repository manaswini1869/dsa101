class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_of_maxes(arr):
            n = len(arr)
            stack = []
            total = 0
            for i in range(n + 1):
                while stack and (i == n or arr[i] >= arr[stack[-1]]):
                    j = stack.pop()
                    left = stack[-1] if stack else -1
                    total += arr[j] * (j - left) * (i - j)
                stack.append(i)
            return total

        return sum_of_maxes(nums) + sum_of_maxes([-x for x in nums])

        # # complexity O(n*n)
        # n = len(nums)
        # ans = 0

        # for i in range(n):
        #     for j in range(i, n):
        #         high, low = max(nums[i:j+1]), min(nums[i:j+1])
        #         ans += high - low
        # return ans
