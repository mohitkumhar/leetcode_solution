class Solution {
public:
    int target;

    int minCostClimbingStairs(vector<int>& cost) {
        target = cost.size();
        vector<int> dp(target + 1, 0);

        dp[0] = 0;
        dp[1] = 0;

        dp[2] = min(cost[0], cost[1]);

        for (int i = 3; i <= target; i++) {
            dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2]);
        }
        return dp[target];
    }
};