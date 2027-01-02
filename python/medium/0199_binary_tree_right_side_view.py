
# https://leetcode.com/problems/binary-tree-right-side-view/description/
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        from collections import deque
        res = []
        
        q = deque()
        q.append(root)

        while q:
            s = len(q)
            initial_res = len(res)
            for i in range(s):
                node = q.popleft()
                if node:
                    q.append(node.left)
                    q.append(node.right)
                    if len(res) != initial_res:
                        res.pop()
                    res.append(node.val)
        return res