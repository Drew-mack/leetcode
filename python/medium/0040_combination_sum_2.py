
# https://leetcode.com/problems/combination-sum-ii/
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, c = [], []
        candidates.sort()

        def dfs(i, combination, sum):
            if sum == target:
                res.append(combination.copy())
                return

            if i >= len(candidates) or sum > target:
                return

            combination.append(candidates[i])
            dfs(i + 1, combination, sum + candidates[i])

            dup = candidates[i]

            while (i + 1 < len(candidates) and candidates[i] == candidates[i + 1]): i += 1
            combination.pop()
            dfs(i + 1, combination, sum)

        
        dfs(0, c, 0)
        return res