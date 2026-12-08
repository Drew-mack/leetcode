
# https://leetcode.com/problems/combination-sum/
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res, combination = [], []

        def dfs(i, combination, sum):
            
            if sum == target:
                res.append(combination.copy())
                return
            
            if i >= len(candidates) or sum > target:
                return
            
            combination.append(candidates[i])
            dfs(i, combination, sum + candidates[i])

            combination.pop()
            dfs(i + 1, combination, sum)

        dfs(0, combination, 0)
        return res
