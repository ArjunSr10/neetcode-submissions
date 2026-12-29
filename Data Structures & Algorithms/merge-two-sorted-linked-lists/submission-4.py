# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, None)
        res = dummy
        headOne = list1
        headTwo = list2

        while headOne and headTwo:
            if headOne.val < headTwo.val:
                res.next = ListNode(headOne.val, None)
                res = res.next
                headOne = headOne.next
            elif headTwo.val < headOne.val:
                res.next = ListNode(headTwo.val, None)
                res = res.next
                headTwo = headTwo.next
            else:
                res.next = ListNode(headOne.val, None)
                res.next.next = ListNode(headTwo.val, None)
                res = res.next.next
                headOne = headOne.next
                headTwo = headTwo.next

        if headOne:
            res.next = headOne

        else:
            res.next = headTwo

        return dummy.next