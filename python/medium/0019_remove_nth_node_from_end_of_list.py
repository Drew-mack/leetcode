
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # find the size
        fast = slow = head
        size = 0
        while fast:
            slow = slow.next
            size += 1
            fast = fast.next
            if fast:
                size += 1
                fast = fast.next
                
        deleted = head
        prev = next = None
        
        if n == size:
            return head.next

        for i in range(size - n):
            prev = deleted
            deleted = deleted.next
            next = deleted.next
        prev.next = next
        return head