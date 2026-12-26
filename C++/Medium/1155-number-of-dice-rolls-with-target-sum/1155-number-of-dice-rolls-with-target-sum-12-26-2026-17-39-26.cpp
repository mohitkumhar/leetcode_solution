class Solution {
public:
    int MOD = 1e9 + 7;
    int memo[31][1001];

    int solve(int i, int currSum, int n, int k, int target) {
        if (i == n) {
            if (currSum == target)
                return 1;
            return 0;
        }
        if (i >= n)
            return 0;
        if (memo[i][currSum] != -1)
            return memo[i][currSum];

        long result = 0;
        for (int j = 1; j <= k; j++) {
            result = (result + solve(i + 1, currSum + j, n, k, target)) % MOD;
        }
        return memo[i][currSum] = result % MOD;
    }

    int numRollsToTarget(int n, int k, int target) {
        memset(memo, -1, sizeof(memo));
        return solve(0, 0, n, k, target);
    }
};