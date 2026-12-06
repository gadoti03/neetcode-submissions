# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        output = []
        dim_level = 1
        expanded_nodes = deque([root])
        while expanded_nodes:
            level = []
            for _ in range(len(expanded_nodes)):
                node = expanded_nodes.popleft()
                if node:
                    level.append(node.val)

                    expanded_nodes.append(node.left)
                    expanded_nodes.append(node.right)

            if level:
                output.append(level)
        return output
                