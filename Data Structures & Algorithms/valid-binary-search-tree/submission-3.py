# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, minimum, maximum):
            if not node:
                return True
            if not (minimum<node.val<maximum):
                return False
            return (
                bool(dfs(node.left, minimum, node.val) * dfs(node.right, node.val, maximum))
            )
            return True
        return dfs(root, -math.inf, +math.inf)