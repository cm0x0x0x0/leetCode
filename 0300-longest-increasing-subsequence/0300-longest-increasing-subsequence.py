class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        dp = [1] * len(nums)
        
        for i in range(1, len(nums)):
            k = 0
            for j in range(0, i):
                temp = 0

                if nums[j] < nums[i]:
                    temp = dp[j] + 1

                if temp > k:
                    k = temp

            dp[i] = max(dp[i], k)
        
        return max(dp)