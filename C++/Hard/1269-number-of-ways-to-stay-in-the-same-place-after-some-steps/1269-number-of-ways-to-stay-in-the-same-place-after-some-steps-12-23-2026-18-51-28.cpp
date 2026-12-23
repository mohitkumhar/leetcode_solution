class Solution {
public:
    const long long MOD = 1000000007;

    int solve(int i, int currStep, int steps, int arrLen, vector<vector<int>> &memo) {
        if (currStep == steps)
            return i == 0;
        if (i < 0 || i >= arrLen)
            return 0;
        if (memo[i][currStep] != -1)
            return memo[i][currStep];

        int jumpRight = solve(i + 1, currStep + 1, steps, arrLen, memo);
        int jumpLeft = solve(i - 1, currStep + 1, steps, arrLen, memo);
        int stay = solve(i, currStep + 1, steps, arrLen, memo);

        return memo[i][currStep] = (1LL * jumpRight + jumpLeft + stay) % MOD;
    }

    int numWays(int steps, int arrLen) {
        vector<vector<int>> memo(min(arrLen, steps + 1),
                                 vector<int>(steps + 1, -1));
        return solve(0, 0, steps, arrLen, memo);
    }
};