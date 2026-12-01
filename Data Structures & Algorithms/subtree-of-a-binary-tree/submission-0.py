# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        outcome = False
        
        def equal(p,q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            if p.val != q.val:
                return False
            return equal(p.left, q.left)*equal(p.right, q.right)
        
        def dfs(node, subnode):
            nonlocal outcome
            if not node:
                return
            if equal(node, subnode):
                outcome = True
                return
            dfs(node.left, subnode)
            dfs(node.right, subnode)
        
        dfs(root, subRoot)
        return outcome