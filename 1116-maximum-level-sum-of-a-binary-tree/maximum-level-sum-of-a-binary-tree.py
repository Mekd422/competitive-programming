# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:

        q = collections.deque()
        q.append(root)
        max_sum = root.val
        level = 1
        ans = level

        while q:
            level_nums = []
            for _ in range(len(q)):
                node = q.popleft()

                if node:
                    level_nums.append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)

            level_sum = sum(level_nums)
            if level_sum > max_sum:
                ans = level
                max_sum = level_sum
            level += 1
            

        return ans 
                    
