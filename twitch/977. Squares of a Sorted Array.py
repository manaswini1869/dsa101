class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        # complexity O(n)di
        n = len(nums)

        l, r = 0, n-1
        ans = [0]*n

        for i in range(n-1, -1, -1):
            if abs(nums[l]) > abs(nums[r]):
                ans[i] = nums[l] * nums[l]
                l += 1
            else:
                ans[i] = nums[r] * nums[r]
                r -= 1


        return ans

        # ans = []

        # for num in nums:
        #     ans.append(num*num)

        # return sorted(ans)
