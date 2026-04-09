# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:

        q = deque()
        q.append(root)

        res = []
        while q:
            level_size = len(q)
            lev_sum = 0
            for _ in range(level_size):
                node = q.popleft()
                lev_sum += node.val

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            res.append(lev_sum / level_size)

        return res

        