class Solution:
    def monkeyMove(self, n: int) -> int:

        MOD = 10**9 + 7      

        def power(x, n):
            if n == 0:
                return 1

            half = power(x, n//2)

            if n % 2 == 0:
                return (half * half) % MOD
            else:
                return (x * half * half) % MOD


        return (power(2, n) - 2) % MOD