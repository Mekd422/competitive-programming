class Solution:
    def climbStairs(self, n: int) -> int:
      
        memo = {}
        def find_ways(total_steps):

            if total_steps == n:
                return 1
            if total_steps > n:
                return 0
            if total_steps in memo:
                return memo[total_steps]

            memo[total_steps] = (find_ways(total_steps + 1) + find_ways(total_steps + 2))

            return memo[total_steps]

        return find_ways(0)
        