class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        nums.sort()

        max_prod = max(abs(nums[0]*nums[1]), abs(nums[0]*nums[-1]), abs(nums[-1]*nums[-2]))


        return 10**5*max_prod
