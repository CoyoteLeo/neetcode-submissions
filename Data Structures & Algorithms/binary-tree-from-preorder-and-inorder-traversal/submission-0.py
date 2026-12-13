# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        """
        核心思路 (Hash Map 索引 + 前序迭代器分治)：
        1. 用雜湊表預存 inorder 的 {值: 索引}，將每次定位根節點從 O(N) 降為 O(1)。
        2. 利用 preorder「根 -> 左 -> 右」的天然走訪順序，透過迭代器依序消耗根節點，
           遞迴函式僅需維護 inorder 的閉區間邊界 [in_left, in_right]，完全免除陣列切片開銷。
        """
        # 1. 建立中序值到索引的映射表，實現 O(1) 查找
        inorder_idx = {val: idx for idx, val in enumerate(inorder)}
        # 將 preorder 轉為迭代器，每次 next() 依序取得下一棵子樹的根節點
        pre_iter = iter(preorder)

        def build(in_left: int, in_right: int) -> TreeNode | None:
            # Base Case：中序子區間為空，代表無子節點
            if in_left > in_right:
                return None

            # 2. 依前序順序取出當前子樹的根節點
            root_val = next(pre_iter)
            root = TreeNode(root_val)

            # 3. 查表定位根節點在中序陣列的位置，切分左右子樹區間
            mid = inorder_idx[root_val]

            # 關鍵順序：前序是「根 -> 左 -> 右」，必須先建構左子樹消耗完左側節點，再建構右子樹
            root.left = build(in_left, mid - 1)
            root.right = build(mid + 1, in_right)

            return root

        return build(0, len(inorder) - 1)