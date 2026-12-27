# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #cut list in half
        fast = head
        slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        print("before")
        
        # reverse the 2nd half
        second = slow.next
        prev = slow.next = None 
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp 
         
        #now alternate the two halves
        first = head
        second = prev
        while first and second:
            tmp1 = first.next
            tmp2 = second.next
            first.next = second
            second.next = tmp1
            first = tmp1
            second = tmp2