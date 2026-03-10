class Solution:
    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:

        def check(i, set1, set2, target, arr):

            if (set1 > target or set2 > target):
                return False

            if (i == len(nums)):
                return set1 == set2 == target

            a = check(i + 1, set1 * nums[i], set2, target, nums)

            b = check(i + 1, set1, set2 * nums[i], target, nums)

            return a or b




        return check(0, 1, 1, target, nums)
        