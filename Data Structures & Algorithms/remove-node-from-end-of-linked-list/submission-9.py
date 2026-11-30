# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = start = ListNode(0, head)
        end = head

        # we can create n gap between the 2 ptrs 
        while n > 0:
            end = end.next
            n -= 1
        
        while end:
            end = end.next
            start = start.next
        
        start.next = start.next.next
    
        return dummy.next