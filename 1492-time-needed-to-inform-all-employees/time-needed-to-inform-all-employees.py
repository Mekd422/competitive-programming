class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        tree = defaultdict(list)
        for i in range(n):
            if manager[i] != -1:
                tree[manager[i]].append(i)

        q = deque([(headID, 0)]) 
        max_time = 0

        while q:
            emp, time = q.popleft()
            max_time = max(max_time, time)

            for sub in tree[emp]:
                q.append((sub, time + informTime[emp]))

        return max_time