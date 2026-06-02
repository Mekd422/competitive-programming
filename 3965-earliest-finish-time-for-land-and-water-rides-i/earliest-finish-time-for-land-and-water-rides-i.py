class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        answer = float('inf')

        for i in range(len(landStartTime)):
            for j in range(len(waterStartTime)):

                finish_land = landStartTime[i] + landDuration[i]
                start_water = max(waterStartTime[j], finish_land)
                finish1 = start_water + waterDuration[j]

                finish_water = waterStartTime[j] + waterDuration[j]
                start_land = max(landStartTime[i], finish_water)
                finish2 = start_land + landDuration[i]

                answer = min(answer, finish1, finish2)

        return answer