# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        second = slow.next
        slow.next = None

        prev = None

        while second:
            saved = second.next
            second.next = prev
            prev = second
            second = saved
        
        first = head

        second = prev

        while first and second:
            saved1 = first.next
            saved2 = second.next
            first.next = second
            first = saved1
            second.next = first
            second = saved2


        
        




        





        