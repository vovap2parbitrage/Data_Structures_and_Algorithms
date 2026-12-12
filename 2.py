# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        result = ListNode()
        m_ptr = result
        have_p1 = False
        while(l1 != None and l2 != None):
            addend = l1.val + l2.val + (1 if have_p1 else 0)
            have_p1 = True if addend > 9 else False
            addend %= 10
            m_ptr.next = ListNode(addend)
            m_ptr = m_ptr.next
            l1 = l1.next
            l2 = l2.next
        while l1 != None:
            addend = l1.val + (1 if have_p1 else 0)
            have_p1 = True if addend > 9 else False
            addend %= 10
            m_ptr.next = ListNode(addend)
            m_ptr = m_ptr.next
            l1 = l1.next
        while l2 != None:
            addend = l2.val + (1 if have_p1 else 0)
            have_p1 = True if addend > 9 else False
            addend %= 10
            m_ptr.next = ListNode(addend)
            m_ptr = m_ptr.next
            l2 = l2.next
        if have_p1 == 1:
            m_ptr.next = ListNode(1)
        return result.next

l1 = ListNode(1)
l1.next = ListNode(8)
l2 = ListNode(0)
print(Solution().addTwoNumbers(l1, l2))