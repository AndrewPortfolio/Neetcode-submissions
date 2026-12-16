# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = 0
        visit = 0

        def dfs(node):
            nonlocal res, visit
            
            if not node:
                return

            dfs(node.left)
            if visit == k:
                res = node.val 
                return 
            
            visit += 1
            if visit == k:
                res = node.val 
                visit += 1
                return 
            
            dfs(node.right)
        

        dfs(root)
        return res