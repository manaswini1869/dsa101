class Solution:
    def search(self, nums: list[int], target: int) -> int:

        n = len(nums)
        l = 0
        r = n-1
        if nums[l] == target:
            return l
        if nums[r] == target:
            return r

        while l <= r:
            mid = (l+r) // 2

            if nums[mid] == target:
                return mid
            if nums[mid] >= nums[l]:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1


        return -1

        # complexity = O(n)
        # n = len(nums)
        # for idx, num in enumerate(nums):
        #     if num == target:
        #         return idx

        # return -1
