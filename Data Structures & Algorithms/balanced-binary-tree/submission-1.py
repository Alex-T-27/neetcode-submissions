# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root: 
            return True
    
    #B1: Get height of each node
    #B2: If max(node.left,node.right)-1> min(node.left, node.right): false
    #B3: Recursive every node
        def height(node):
            if not node:
                return 0
            return 1 + max(height(node.left), height(node.right))

        left = height(root.left)
        right = height(root.right)

        if abs(left-right) > 1:
             return False

        return self.isBalanced(root.left) and self.isBalanced(root.right)

