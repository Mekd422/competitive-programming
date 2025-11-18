class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        
        F0 = sum(i * nums[i] for i in range(n))
        max_value = F0
        curr = F0

        for k in range(1, n):
            curr = curr + total_sum - n * nums[n - k]
            max_value = max(max_value, curr)

        return max_value