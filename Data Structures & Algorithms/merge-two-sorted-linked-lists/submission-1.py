# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        one = list1
        two = list2
        tail = dummy

        while one and two:
            if one.val < two.val:
                tail.next = one
                one = one.next
            else:
                tail.next = two
                two = two.next
            tail = tail.next
        tail.next = one if one else two
        return dummy.next

