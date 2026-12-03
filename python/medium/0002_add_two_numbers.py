
#https://leetcode.com/problems/add-two-numbers/description/
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = l1
        curr2 = l2
        carry = False
        dummy = ListNode()
        curr = dummy

        while curr1 and curr2:            

            num1 = curr1.val
            num2 = curr2.val

            added = num1 + num2
            if carry:
                added += 1
                carry = False

            if added > 9:
                carry = True
                added -= 10
            print(added)

            curr.next = ListNode(added)
            curr = curr.next

            curr1 = curr1.next
            curr2 = curr2.next
        
        # when l1 longer than l2
        if curr1:
            curr.next = curr1
            while carry:
                if curr.next:
                    curr.next.val += 1
                if not curr.next and carry:
                    curr.next = ListNode(1)

                carry = False
                if curr.next.val > 9:
                    curr.next.val -= 10
                    carry = True
                curr = curr.next

        # when l2 longer than l1
        if curr2:
            curr.next = curr2
            while carry:
                if curr.next:
                    curr.next.val += 1
                if not curr.next and carry:
                    curr.next = ListNode(1)
        
                carry = False
                if curr.next.val > 9:
                    curr.next.val -= 10
                    carry = True
                curr = curr.next
        if carry:
            curr.next = ListNode(1)

        return dummy.next
