# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:

        if depth == 1:
            new_root = TreeNode(val)
            new_root.left = root
            return new_root


        q = collections.deque()
        q.append(root)
        curr_dept = 1

        while q:

            if curr_dept == depth - 1:
                for _ in range(len(q)):
                    node = q.popleft()

                    if node:
                        old_left = node.left
                        old_right = node.right

                        node.left = TreeNode(val)
                        node.left.left = old_left

                        node.right = TreeNode(val)
                        node.right.right = old_right

                return root

            else:
                for _ in range(len(q)):
                    node = q.popleft()

                    if node:
                        q.append(node.left)
                        q.append(node.right)
                curr_dept += 1

                