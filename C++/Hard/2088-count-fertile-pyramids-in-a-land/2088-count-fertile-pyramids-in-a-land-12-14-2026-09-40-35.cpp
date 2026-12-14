class Solution {
public:
    int countPyramids(vector<vector<int>>& grid) {
        int n = grid[0].size();
        auto count = [&](auto&& rows) {
            vector<int> prv(n + 2), cur(n + 2);
            int ans = 0;
            for (const auto& row : rows) {
                for (int c = 0; c < n; c++) {
                    int above = min(prv[c], min(prv[c + 1], prv[c + 2]));
                    cur[c + 1] = row[c] * (above + 1);
                    ans += row[c] * above;
                }
                swap(prv, cur);
            }
            return ans;
        };
        return count(grid) + count(grid | views::reverse);
    }
};