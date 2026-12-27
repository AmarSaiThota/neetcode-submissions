# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        curr = head

        count = 0

        while curr:
            curr = curr.next
            count += 1

        prev = dummy

        for i in range(count - n):
            prev = prev.next
        prev.next = prev.next.next

        return dummy.next

        