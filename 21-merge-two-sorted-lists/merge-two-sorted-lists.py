
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        res = ListNode(0)
        temp = res

        while list1 and list2:
            if list1.val < list2.val:
                temp.next = list1
                list1 = list1.next
            else:
                temp.next = list2
                list2 = list2.next

            temp = temp.next

        temp.next = list1 if list1 else list2

        return res.next
