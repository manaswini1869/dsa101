class Solution:
    def reorganizeString(self, s: str) -> str:

        ans = ""
        n = len(s)

        freq = defaultdict(int)

        for ch in s:
            freq[ch] += 1

        heap = []
        for k, v in freq.items():
            heap.append((-1*v, k))

        heapq.heapify(heap)
        prev = ""
        while heap or prev:
            if not heap:
                return ""

            fr, ch = heapq.heappop(heap)
            ans += ch

            fr += 1
            if prev:
                heapq.heappush(heap, prev)
                prev = None

            if fr < 0:
                prev = (fr, ch)

        return ans
