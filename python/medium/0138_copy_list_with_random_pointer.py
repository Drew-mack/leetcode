
# https://leetcode.com/problems/copy-list-with-random-pointer/
"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # I think I want to create a dict so store old nodes and copied nodes
        copies = defaultdict()
        copies[None] = None
        curr = head

        # first pass I want to just create all nodes and add them to dict
        while curr:
            curr_copy = Node(0, None, None)
            copies[curr] = curr_copy
            curr = curr.next

        # now I want to add val and next and random
        curr = head
        while curr:
            temp = copies[curr]
            temp.val = curr.val
            temp.next = copies[curr.next]
            temp.random = copies[curr.random]
            curr = curr.next
        return copies[head]