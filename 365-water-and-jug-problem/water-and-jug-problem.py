class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        if target > x + y:
            return False
        
        q = deque([(0, 0)])
        visited = set()

        while q:
            a, b = q.popleft()
            
            if a == target or b == target or a + b == target:
                return True
            
            if (a, b) in visited:
                continue
            visited.add((a, b))
            
            q.append((x, b))
            q.append((a, y))
            
            q.append((0, b))
            q.append((a, 0))
            
            pour = min(a, y - b)
            q.append((a - pour, b + pour))
            
            pour = min(b, x - a)
            q.append((a + pour, b - pour))
        
        return False
            