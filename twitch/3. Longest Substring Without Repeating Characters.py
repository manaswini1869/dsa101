class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        n = len(s)
        if n == 0:
            return 0
        if n < 2:
            return 1

        l = 0
        ans = 1
        tracker = set(s[l])
        for r in range(1, n):
            while s[r] in tracker:
                tracker.remove(s[l])
                l += 1
            tracker.add(s[r])
            ans = max(len(tracker), ans)

        return ans
