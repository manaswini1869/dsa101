# complexity O(nlogn)
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        intervals.sort()

        ans = [intervals[0]]

        n = len(intervals)

        for i in range(1, n):
            st, end = intervals[i]
            if ans[-1][1] >= st:
                ans[-1][1] = max(end, ans[-1][1])
            else:
                ans.append([st, end])

        return ans
