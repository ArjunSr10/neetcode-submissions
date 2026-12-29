# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode(0, None)
        dummy = res
        carry = 0
        remainder = 0

        while l1 or l2 or carry:

            if l1 and l2:
                addition = l1.val + l2.val

            elif l1:
                addition = l1.val

            elif l2:
                addition = l2.val
            
            else:
                addition = 0

            addition += carry
            remainder = addition % 10

            res.next = ListNode(remainder, None)
            res = res.next

            carry = addition // 10

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next


        return dummy.next