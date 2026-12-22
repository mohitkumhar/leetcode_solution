class Solution {
public:
    int target;

    int solve(int i, vector<int>& cost, vector<int>& memo) {

        if (i >= target)
            return 0;
        if (memo[i] != -1)
            return memo[i];

        int jumpOne = solve(i + 1, cost, memo);
        int jumpTwo = solve(i + 2, cost, memo);

        return memo[i] = cost[i] + min(jumpOne, jumpTwo);
    }

    int minCostClimbingStairs(vector<int>& cost) {
        target = cost.size();
        vector<int> memo(target, -1);

        return min(solve(0, cost, memo), solve(1, cost, memo));
    }
};