# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # find len(list)
        dummy = head
        count = 0
        while dummy:
            dummy = dummy.next
            count += 1
        n = count-n # position

        if n == 0:
            return head.next
        dummy = head
        print(dummy.val, dummy.next.val)
        count = 0
        while count != n-1:
            dummy = dummy.next
            count+=1
        temp = dummy.next.next
        dummy.next = temp
        return head