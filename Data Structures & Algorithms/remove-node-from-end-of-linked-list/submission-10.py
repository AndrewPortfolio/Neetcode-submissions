# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        remove = dummy 
        end = head

        while n > 0:
            end = end.next
            n -= 1

        while end:
            remove = remove.next
            end = end.next
        
        remove.next = remove.next.next

        return dummy.next