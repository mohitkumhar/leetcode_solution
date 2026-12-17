class Solution {
public:
    double memo[101][101];

    double solve(int i, int j, int poured) {
        if (i == 0 && j == 0)
            return memo[i][j] = poured;
        if (i < j || i < 0 || j < 0)
            return 0.0;
        if (memo[i][j] != -1)
            return memo[i][j];

        double leftGlass = (solve(i - 1, j - 1, poured) - 1) / 2.0;
        double rightGlass = (solve(i - 1, j, poured) - 1) / 2.0;

        if (leftGlass < 0)
            leftGlass = 0.0;
        if (rightGlass < 0)
            rightGlass = 0.0;

        return memo[i][j] = leftGlass + rightGlass;
    }

    double champagneTower(int poured, int query_row, int query_glass) {
        for (int i = 0; i < 101; i++) {
            for (int j = 0; j < 101; j++) {
                memo[i][j] = -1;
            }
        }
        return min(1.0, solve(query_row, query_glass, poured));
    }
};