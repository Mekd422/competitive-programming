# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minimumOperations(self, root: Optional[TreeNode]) -> int:

        def minOpe(nums):
            sorted_nums = sorted(nums)
            
            index_map = {v: i for i, v in enumerate(nums)}
            swaps = 0

            for i in range(len(nums)):

                if nums[i] == sorted_nums[i]:
                    continue
                
                swaps += 1
                
                correct_idx = index_map[sorted_nums[i]]
                index_map[nums[i]] = correct_idx
                nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
            
            return swaps



        operations = 0
        q = collections.deque()
        q.append(root)

        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                operations += minOpe(level)

        return operations 