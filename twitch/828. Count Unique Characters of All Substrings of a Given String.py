# complexity O(n)

class Solution:
    def uniqueLetterString(self, s: str) -> int:

        n = len(s)

        mapper = defaultdict(list)
        for i in range(n):
            if s[i] not in mapper:
                mapper[s[i]].append(-1)
            mapper[s[i]].append(i)
        for k, _ in mapper.items():
            mapper[k].append(n)

        count = 0

        for k, v in mapper.items():
            m = len(v)
            for i in range(1, m-1):
                count += (mapper[k][i] - mapper[k][i-1]) * (mapper[k][i+1] - mapper[k][i])


        return count



        # O(n**2)
        # count = 0
        # n = len(s)
        # for i in range(n):
        #     for j in range(i, n):
        #         mapper = defaultdict(int)
        #         curr = s[i:j+1]
        #         for k in curr:
        #             mapper[k] += 1
        #         for k, v in mapper.items():
        #             if v == 1:
        #                 count += 1

        # return count