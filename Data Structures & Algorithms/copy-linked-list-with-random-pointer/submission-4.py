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
        if not head:
            return None
        curr = head

        while curr:
            temp = curr.next
            copy = Node(curr.val)
            curr.next = copy
            copy.next = temp
            curr = copy.next
        
        curr = head

        while curr:
            if curr.random:
                copy = curr.next
                copy.random = curr.random.next
            curr = curr.next.next
        
        curr = head
        dummy = Node(0)
        copy_curr = dummy
        while curr:
            copy = curr.next
            curr.next = copy.next
            
            copy_curr.next = copy
            copy_curr = copy
            curr = curr.next
        return dummy.next

            
