class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:

        dp = {(0, 0): 0}

        for s in strs:
            zeroes = ones = 0

            for char in s:
                if char == "0":
                    zeroes += 1
                else:
                    ones += 1

            newdp = {}
            for s, v in dp.items():
                prevzeroes, prevones = s
                newzeroes = prevzeroes + zeroes
                newones = prevones + ones

                if newzeroes <= m and newones <= n:
                    if ((newzeroes, newones) not in dp) or (dp[(newzeroes, newones)] < v + 1):
                        newdp[(newzeroes, newones)] = v + 1

            dp.update(newdp)

        return max(dp.values())
                




        