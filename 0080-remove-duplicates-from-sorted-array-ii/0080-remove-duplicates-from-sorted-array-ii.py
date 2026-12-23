class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        index = it = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                it += 1
            else:
                it = 1

            if it <= 2:
                nums[index] = nums[i]
                index += 1
        return index
        
