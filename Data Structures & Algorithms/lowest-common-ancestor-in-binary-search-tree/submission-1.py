# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # p
        l_p = []
        node = root
        while node.val != p.val:
            l_p.append(node)
            if p.val < node.val:
                node = node.left
            else:
                node = node.right
        l_p.append(node)

        # q
        l_q = []
        node = root
        while node.val != q.val:
            l_q.append(node)
            if q.val < node.val:
                node = node.left
            else:
                node = node.right
        l_q.append(node)

        for i in range(min(len(l_p), len(l_q))):
            if l_p[i] != l_q[i]:
                return l_p[i-1]
        return l_p[i]