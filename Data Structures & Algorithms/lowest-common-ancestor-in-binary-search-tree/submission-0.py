# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        d = {}
        def dfs(node, l):
            if not node:
                return

            l = list(l)
            l.append(node)
            d[node.val] = l

            dfs(node.left, l)
            dfs(node.right, l)
        dfs(root, [])
        
        l_p = d[p.val]
        l_q = d[q.val]

        for i in range(min(len(l_p), len(l_q))):
            if l_p[i].val != l_q[i].val:
                return l_p[i-1]
        return l_p[i]