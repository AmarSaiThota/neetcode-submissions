# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)

        total = 0 
        carry = 0

        curr = dummy

        while l1 or l2:
            if l1 and l2:
                digit1 = l1.val
                digit2 = l2.val
                l1 = l1.next
                l2 = l2.next
            elif l1:
                digit1 = l1.val
                digit2 = 0
                l1 = l1.next
            else:
                digit1 = 0
                digit2 = l2.val
                l2 = l2.next


            total = digit1 + digit2
            total += carry
            ones = total%10
            tens = (total//10)%10
            carry = tens
            curr.next = ListNode(ones)
            curr = curr.next
            if carry > 0:
                curr.next = ListNode(carry)
                
        return dummy.next
        
            

