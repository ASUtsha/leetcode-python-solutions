class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        def reverseList(temp,newhead):
            for i in range(k):
                temp2 = temp.next
                temp.next = newhead
                newhead = temp
                temp = temp2
            return newhead

        previousNode = dummy = ListNode(0)
        dummy.next = head
        cur = dummy.next
        count = 1
        while cur:
            if count == 1:
                temp = cur
            if count == k:
                newHead = cur.next
                previousNode.next = reverseList(temp, newHead)
                previousNode = temp
                cur = newHead
                count = 1
                continue
            cur = cur.next
            count += 1

        return dummy.next