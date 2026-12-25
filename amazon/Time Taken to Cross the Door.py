class Solution:
    def timeTaken(self, arrival: list[int], state: list[int]) -> list[int]:
        from collections import deque

        # complexity = O(n) since each person is processed exactly once and each queue operation is O(1)
        # space complexity = O(n) due to the use of two queues to store the indices of people waiting to enter or exit
        # the door, where n is the number of people.

        n = len(arrival)
        prev = -1
        exit_q = deque()
        enter_q = deque()

        t = 0
        i = 0

        ans = [0]*n

        while i < n or exit_q or enter_q:

            while i < n and arrival[i] <= t:
                (exit_q if state[i] else enter_q).append(i)

                i += 1

            if not enter_q and not exit_q:
                prev = -1
                t = arrival[i]
                continue

            if prev == 0:
                go = enter_q if enter_q else exit_q
            else:
                go = exit_q if exit_q else enter_q

            person = go.popleft()
            ans[person] = t
            prev = state[person]
            t += 1

        return ans
