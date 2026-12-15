# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        l = []
        curr = head
        while curr is not None:
            if curr in l:
                return True
            else:
                l.append(curr)
                curr = curr.next
        return False


        