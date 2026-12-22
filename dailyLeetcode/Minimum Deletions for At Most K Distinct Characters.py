class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        unique = set(s)
        n = len(unique)
        if n == k:
            return 0
        mapper = defaultdict(int)
        for ch in s:
            mapper[ch] += 1
        heap = []
        for i, v in mapper.items():
            heapq.heappush(heap, (v, i))
        count = 0
        while len(heap) > k:
            fre, _ = heapq.heappop(heap)
            count += fre

        return count