# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:

        def dfs(node, leaf_sequ):
            if not node:
                return 

            if not node.left and not node.right:
                leaf_sequ.append(node.val)

            dfs(node.left, leaf_sequ)
            dfs(node.right, leaf_sequ)

            return leaf_sequ


        return dfs(root1, []) == dfs(root2, [])

        