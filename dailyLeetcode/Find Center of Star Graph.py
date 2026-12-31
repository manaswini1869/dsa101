class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:

        first, second = edges[0][0], edges[0][1]

        return first if first in edges[-1] else second

        # mapper = defaultdict(list)
        # n = 1
        # for k, v in edges:
        #     mapper[k].append(v)
        #     mapper[v].append(k)
        #     n = max(n, k, v)

        # for k, v in mapper.items():
        #     if len(v) == n-1:
        #         print("hello")
        #         return k
