class Solution {
public:
    int solve(int n, vector<int>& memo) {
        if (n == 1)
            return 1;
        if (memo[n] != -1)
            return memo[n];

        int maxProd = INT_MIN;

        for (int i = 1; i < n; i++) {
            int prod = i * max(n - i, solve(n - i, memo));

            maxProd = max(maxProd, prod);
        }

        return memo[n] = maxProd;
    }

    int integerBreak(int n) {
        vector<int> memo(n + 1, -1);

        return solve(n, memo);
    }
};