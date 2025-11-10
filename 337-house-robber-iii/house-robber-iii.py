# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def helper(node):
            if not node:
                return (0, 0)
            left_not, left_rob = helper(node.left)
            right_not, right_rob = helper(node.right)

            not_rob = max(left_not, left_rob) + max(right_not, right_rob)
            rob_here = node.val + left_not + right_not

            return (not_rob, rob_here)

        not_root, rob_root = helper(root)
        return max(not_root, rob_root)