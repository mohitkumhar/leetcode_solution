class Solution {
public:
    int n;

    int solve(int i, int remainingWalls, vector<int>& cost, vector<int>& time,
              vector<vector<int>>& memo) {
        if (remainingWalls <= 0)
            return 0;
        if (i >= n)
            return 1e9;
        if (memo[i][remainingWalls] != -1)
            return memo[i][remainingWalls];

        int paintWall = cost[i] + solve(i + 1, remainingWalls - 1 - time[i],
                                        cost, time, memo);
        int skipWall = solve(i + 1, remainingWalls, cost, time, memo);

        return memo[i][remainingWalls] = min(paintWall, skipWall);
    }

    int paintWalls(vector<int>& cost, vector<int>& time) {
        n = cost.size();
        vector<vector<int>> memo(n + 1, vector<int>(n + 1, -1));

        return solve(0, n, cost, time, memo);
    }
};