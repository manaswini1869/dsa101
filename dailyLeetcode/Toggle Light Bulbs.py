class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        # complexity O(n+d)

        on = [False] * 101

        for bulb in bulbs:
            on[bulb] = not on[bulb]

        ans = []

        for i in range(1, 101):
            if on[i]:
                ans.append(i)

        return ans

        # complexity O(n)
        # n = len(bulbs)
        # on = set()

        # for i in range(n):
        #     if bulbs[i] in on:
        #         on.discard(bulbs[i])
        #     else:
        #         on.add(bulbs[i])

        # return sorted(list(on))
