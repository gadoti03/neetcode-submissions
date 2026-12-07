# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # we should bring the maximum so far
        good = 0
        def dfs(node, maximum):
            nonlocal good
            if not node:
                return
            else:
                if node.val >= maximum:
                    good += 1
                    maximum = node.val
                dfs(node.left, maximum)
                dfs(node.right, maximum)
        dfs(root, -100)
        return good