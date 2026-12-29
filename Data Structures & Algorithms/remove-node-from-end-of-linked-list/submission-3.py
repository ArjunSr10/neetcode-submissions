# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        firstPassHead = head
        secondPassHead = head

        while firstPassHead:
            length += 1
            firstPassHead = firstPassHead.next

        nodeToRemove = length - n + 1

        if nodeToRemove == 1:
            return head.next

        counter = 1

        while counter < nodeToRemove - 1:
            secondPassHead = secondPassHead.next
            counter += 1

        secondPassHead.next = secondPassHead.next.next

        return head

        





