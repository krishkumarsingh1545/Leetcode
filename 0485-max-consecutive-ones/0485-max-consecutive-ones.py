class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        s = 0
        m = s
        for i in nums:
            if i:
                s += 1
                if s > m: m = s
            else:
                s = 0

        return m