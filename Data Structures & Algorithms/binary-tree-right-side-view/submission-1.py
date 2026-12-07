from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        """
        核心思路 (右優先 BFS 層序走訪 + 深度首次造訪標記)：
        每一層都固定「先推進右子節點、再推進左子節點」。
        因此每一層第一個被彈出的非空節點，必定是該層最右側的節點。
        利用 depth == len(ans) 判斷該深度是否尚未記錄過，首次到達即收錄答案。
        """
        ans = []
        queue = deque([(root, 0)])

        while queue:
            node, depth = queue.popleft()
            if not node:
                continue

            # 首次造訪該深度，由於同層永遠是右子樹優先入隊，此節點即為該層最右視角
            if depth == len(ans):
                ans.append(node.val)

            # 必須連同 depth + 1 包成元組入隊，否則下一輪解包會觸發 TypeError
            queue.append((node.right, depth + 1))
            queue.append((node.left, depth + 1))

        return ans