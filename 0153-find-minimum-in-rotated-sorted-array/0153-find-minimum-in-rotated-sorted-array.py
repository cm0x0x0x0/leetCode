class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)
        minIdx = 0
        minVal = float('inf')

        for idx, e in enumerate(nums):
            if e < minVal:
                minVal = e
                minIdx = idx
        
        return minVal


