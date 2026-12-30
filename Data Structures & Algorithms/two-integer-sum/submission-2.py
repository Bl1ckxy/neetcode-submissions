class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i , num in enumerate(nums):
            link = target - num
            if link in seen:
                return [seen[link],i]
            seen[num] = i
        return []
    