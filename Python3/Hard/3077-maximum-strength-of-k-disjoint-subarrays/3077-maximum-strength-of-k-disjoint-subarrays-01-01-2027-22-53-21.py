class Solution:
    def maximumStrength(self, nums: List[int], k: int) -> int:
        
        memo = [[[-inf,-inf] for _ in range(k+1)] for _ in range(len(nums))]
        def dp(i, k, empty):
            if len(nums)-i+1<k:
                return -inf
            
            if i==len(nums):
                if k==1 and empty==0:
                    return 0
                return -inf
                        
            if memo[i][k][empty] != -inf:
                return memo[i][k][empty]
            
            if empty:
                sign = 1 if k%2==1 else -1
                startNew = dp(i+1, k, 0) + sign * nums[i] * k
                include = startNew
                skip = dp(i+1, k, 1)
            else:
                sign = 1 if k%2==1 else -1
                include = dp(i+1, k, 0) + sign * nums[i] * k
                
                if k-1==0:
                    startNew = 0
                    skip = 0
                else:
                    sign = 1 if (k-1)%2==1 else -1
                    startNew = dp(i+1, k-1, 0) + sign * nums[i] * (k-1)
                    skip = dp(i+1, k-1, 1)
                    
            memo[i][k][empty] = max(startNew, include, skip)
            
            return memo[i][k][empty]
        
        return dp(0,k,1)