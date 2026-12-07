# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        ans = []
        def bfs(node, depth, _ans):
            if not node:
                return
            if len(_ans) == depth:
                ans.append(node.val)
            
            bfs(node.right, depth + 1, _ans)
            bfs(node.left, depth + 1, _ans)
                
        bfs(root, 0, ans)
        return ans
