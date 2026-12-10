class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        maps = defaultdict(int)

        for idx, num in enumerate(nums):
            maps[num] = idx

        for op in operations:
            old, new = op
            maps[new] = maps.pop(old)

        return sorted(maps, key=maps.get)
