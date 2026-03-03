class Solution:
    def duplicateZeros(self, arr: List[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        n = len(arr)
        zeros = arr.count(0)

        arr.extend([0] * zeros)

        i = n - 1
        j = len(arr) - 1

        while i >= 0:
            arr[j] = arr[i]

            if arr[i] == 0:
                j -= 1
                arr[j] = 0

            i -= 1
            j -= 1

        del arr[n:]

            