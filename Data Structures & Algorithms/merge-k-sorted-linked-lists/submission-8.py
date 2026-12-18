# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        #print(lists[0])
        while len(lists) > 1:
            mergedIntervals = []
            for i in range(0, len(lists), 2):
                list1 = lists[i]
                list2 = lists[i+1] if (i+1) < len(lists) else None
                mergedIntervals.append(self.mergeInts(list1, list2))
            lists = mergedIntervals
        
        return lists[0]

    def mergeInts(self, l1, l2):
        if not l2:
            return l1
        
        dummy = node = ListNode()
        
        while l1 and l2:
            if l1.val < l2.val:
                node.next = l1
                l1 = l1.next
            else:
                node.next = l2
                l2 = l2.next
            node = node.next
        
        node.next = l1 or l2

        return dummy.next