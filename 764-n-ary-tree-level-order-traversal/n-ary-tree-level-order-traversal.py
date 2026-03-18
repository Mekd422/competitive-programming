"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def levelOrder(self, root: 'Node') -> List[List[int]]:
        res = []
        q = collections.deque()
        q.append(root)

        while q:
            level = []

            for i in range(len(q)):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    for child in node.children:
                        q.append(child)

            if level:
                res.append(level)

        return res 
        