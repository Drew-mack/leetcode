
# https://leetcode.com/problems/binary-tree-paths/
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        res = []
        path = ""

        def dfs(node, path):
            if not node:
                return
            left, right = node.left, node.right
            path += str(node.val)
            if not left and not right:
                res.append(path)
                return
            dfs(left, path + "->")
            dfs(right, path + "->")
        
        dfs(root, path)

        return res