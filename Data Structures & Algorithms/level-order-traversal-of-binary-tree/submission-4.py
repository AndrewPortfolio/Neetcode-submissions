# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        queue = collections.deque()
        queue.append(root)
        res = []
        
        while queue:
            len_q = len(queue)
            lvl = []
            for i in range(len_q):
                q = queue.popleft()
                if q:
                    lvl.append(q.val)
                    queue.append(q.left)
                    queue.append(q.right)
            if lvl:
                res.append(lvl)

        return res