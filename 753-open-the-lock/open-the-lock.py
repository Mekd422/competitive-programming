class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:

        if "0000" in deadends:
            return -1
        

        q = collections.deque([("0000", 0)])
        visited = set(["0000"])

        while q:
            state, steps = q.popleft()

            if state == target:
                return steps

            for i in range(4):
                digit = int(state[i])

                for move in [-1, 1]:
                    new_digit = (digit + move) % 10
                    new_state = state[:i] + str(new_digit) + state[i + 1:]
                    
                    if new_state not in visited and new_state not in deadends:
                        visited.add(new_state)
                        q.append((new_state, steps  + 1))

        return -1


