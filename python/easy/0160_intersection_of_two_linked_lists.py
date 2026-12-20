
# https://leetcode.com/problems/intersection-of-two-linked-lists/?envType=problem-list-v2&envId=hash-table
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        seen = set()

        temp = headA
        while temp:
            seen.add(temp)
            temp = temp.next

        temp = headB
        while temp:
            if temp in seen:
                return temp
            temp = temp.next

        return None