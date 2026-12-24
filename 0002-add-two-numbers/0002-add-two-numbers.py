# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        
        head = cur = ListNode(0)
        carry = 0

        while l1 or l2 or carry:
            s = carry

            if l1:
                s += l1.val
                l1 = l1.next

            if l2:
                s += l2.val
                l2 = l2.next

            carry, digit = divmod(s, 10)
            cur.next = ListNode(digit)
            cur = cur.next

        return head.next
        
        