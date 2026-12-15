# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        ll = ListNode()
        if list1 == None:
            return list2
        if list2 == None:
            return list1
        curr = ll
        while list1 is not None and list2 is not None: 
            if list1.val < list2.val:
                curr.next = list1
                curr = curr.next
                list1 = list1.next
            else:
                curr.next = list2
                curr = curr.next
                list2 = list2.next
        curr.next = list1 if list1 is not None else list2
        return ll.next

         

        