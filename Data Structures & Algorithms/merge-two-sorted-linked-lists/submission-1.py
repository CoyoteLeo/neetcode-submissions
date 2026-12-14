# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        """
        核心思路 (迭代雙指標 + Dummy Head 原地拼接)：
        1. 建立虛擬頭節點 dummy 作為新串列的錨點，並用工作指標 cur 追蹤目前合併串列的尾端。
        2. 同時走訪 list1 與 list2，每次挑選節點值較小的一方接到 cur.next，並推進對應指標。
        3. 當其中一條串列走完時，直接將另一條剩餘的已排序部分整串掛接到 cur.next 即可。
        """
        # 建立虛擬頭節點 (Dummy Head)，免除判斷新串列頭節點歸屬的邊界處理
        dummy = cur = ListNode()

        # 雙指標同步比較並原地串接較小節點
        while list1 and list2:
            if list1.val < list2.val:
                cur.next = list1
                list1 = list1.next
            else:
                cur.next = list2
                list2 = list2.next
            cur = cur.next

        # 將尚未走完的剩餘串列（必為已排序）直接整段接在尾端
        cur.next = list1 or list2

        return dummy.next