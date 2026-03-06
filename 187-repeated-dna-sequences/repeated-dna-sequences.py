class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        count = {}
        res = []

        left = 0
        for right in range(9, len(s)):
            if s[left:right + 1] not in count:
                count[s[left:right + 1]] = 1
            else:
                if count[s[left:right + 1]] == 1:
                    res.append(s[left:right + 1])
                    count[s[left:right + 1]] += 1
            left += 1

        return res