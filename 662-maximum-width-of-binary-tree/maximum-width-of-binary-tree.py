# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:


        if not root:
            return 0
        
        q = collections.deque([(root, 0)])
        max_width = 0
        
        while q:

            _, first_index = q[0]
            
            level_size = len(q)
            for i in range(level_size):
                node, index = q.popleft()

                index -= first_index

                if node.left:
                    q.append((node.left, 2 * index))
                if node.right:
                    q.append((node.right, 2 * index + 1))
                
                if i == level_size - 1:
                    max_width = max(max_width, index + 1)


        return max_width
                
        