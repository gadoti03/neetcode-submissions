# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # per ogni nodo
        # somma depth destra e sinistra -> se massima, si registra
        # si restituisce la max delle due

        max_diameter = 0
        def diameter(node):
            nonlocal max_diameter
            if not node:
                return 0
            left = diameter(node.left)
            right = diameter(node.right)
            max_diameter = max(max_diameter, left+right)

            return 1+max(left, right)
        diameter(root)
        return max_diameter