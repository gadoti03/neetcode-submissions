# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        expanded_nodes = deque([root])
        output = []

        while expanded_nodes:
            first_taken = False
            for i in range(len(expanded_nodes)):
                node = expanded_nodes.popleft()
                if node and not first_taken:
                    output.append(node.val)
                    first_taken = True
                
                if node:
                    expanded_nodes.append(node.right)
                    expanded_nodes.append(node.left)
        return output