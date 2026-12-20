class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l, r = 0, len(numbers) - 1
        for i in range(r+1):
            print((numbers[l], numbers[r]))
            if (numbers[l] + numbers[r]) == target:
                return [l+1, r+1]
            elif (numbers[l] + numbers[r]) > target:
                r -= 1
            else:
                l += 1