# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        normal = head
        speedy = head.next
        counter = 1
        while speedy and normal:
            if speedy == normal:
                return True
            if counter % 2 == 0:
                speedy = speedy.next
                normal = normal.next
                counter += 1
            else:
                speedy = speedy.next
                counter += 1
        return False
        