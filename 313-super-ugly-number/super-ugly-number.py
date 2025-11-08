class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        ugly = [1] * n
        k = len(primes)
        pointers = [0] * k
        next_multiples = list(primes)

        for i in range(1, n):
            next_ugly = min(next_multiples)
            ugly[i] = next_ugly

            for j in range(k):
                if next_ugly == next_multiples[j]:
                    pointers[j] += 1
                    next_multiples[j] = ugly[pointers[j]] * primes[j]

        return ugly[-1]