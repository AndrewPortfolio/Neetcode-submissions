# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        serialize = []
        
        def dfsSerialize(node):
            if not node:
                serialize.append("N")
                return serialize
            
            serialize.append(str(node.val))
            dfsSerialize(node.left)
            dfsSerialize(node.right)

        dfsSerialize(root)        
        return ",".join(serialize)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        print(data)
        vals = data.split(",")
        self.i = 0

        def dfsCreate():
            if vals[self.i] == "N":
                self.i += 1
                return None
            
            node = TreeNode(vals[self.i])
            self.i += 1
            node.left = dfsCreate()
            node.right = dfsCreate()

            return node
        
        return dfsCreate()