# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        """
        核心思路 (Divide & Conquer 迭代分治合併)：
        不把 k 條串列從頭依序累加（否則前幾條串列會被重複掃描 k 次，變成 O(N*k)），
        而是模仿 Merge Sort 採用「兩兩配對合併」，每輪讓串列總數減半，
        總共只需 log2(k) 輪即可全部合併完成，將時間複雜度壓到 O(N log k)。
        """
        if not lists:
            return None

        # 輔助函式：合併兩條已排序的鏈結串列，時間 O(n1 + n2)、空間 O(1)
        def merge(node1: ListNode | None, node2: ListNode | None) -> ListNode | None:
            dummy = cur = ListNode()
            
            # 只要兩條串列都還有節點，就挑較小的接在 cur 後方
            while node1 and node2:
                if node1.val <= node2.val:
                    cur.next = node1
                    node1 = node1.next
                else:
                    cur.next = node2
                    node2 = node2.next
                cur = cur.next
            
            # 其中一條走完後，直接把另一條剩餘的部分整段接上即可
            cur.next = node1 if node1 else node2
            return dummy.next

        # 每輪將相鄰的兩條串列配對合併，直到只剩下最後 1 條總串列
        while len(lists) > 1:
            lists = [
                merge(lists[i], lists[i + 1] if i + 1 < len(lists) else None)
                for i in range(0, len(lists), 2)
            ]

        return lists[0]