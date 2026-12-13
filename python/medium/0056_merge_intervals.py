
# https://leetcode.com/problems/merge-intervals/
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = []
        for interval in intervals:
            start, end = interval[0], interval[1]
            if not res:
                res.append([start, end])
            else:
                if start <= res[-1][1]:
                    res[-1][1] = max(end, res[-1][1])
                else:
                    res.append([start, end])
        return res