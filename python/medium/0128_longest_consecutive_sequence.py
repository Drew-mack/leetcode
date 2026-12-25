
# https://leetcode.com/problems/longest-consecutive-sequence/
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ret = 0
        seen = set()
        for num in nums:
            seen.add(num)

        for num in seen:
            longest = 0
            # Starting num
            if num - 1 not in seen:
                while num in seen:
                    longest += 1
                    num += 1
                ret = max(ret, longest)
        return ret