# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        if not root:
            return res

        node_queue = collections.deque()
        node_queue.append(root)

        while node_queue:
            lvl = []
            q_len = len(node_queue)
            for i in range(q_len):
                curr = node_queue.popleft()
                if curr:
                    node_queue.append(curr.left)
                    node_queue.append(curr.right)
                    lvl.append(curr.val)
            if lvl:
                res.append(lvl)

        return res