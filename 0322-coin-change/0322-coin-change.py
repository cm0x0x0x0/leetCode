class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        memo = {}

        def dfs(remain):
            if remain == 0:
                return 0
            
            if remain < 0:
                return float('inf')
            
            if remain in memo:
                return memo[remain]
            
            result = float('inf')
            
            for c in coins:
                result = min(result, dfs(remain-c)+1)
            
            memo[remain] = result
            return result
        

        temp = dfs(amount)
        if temp == float('inf'):
            return -1

        return temp