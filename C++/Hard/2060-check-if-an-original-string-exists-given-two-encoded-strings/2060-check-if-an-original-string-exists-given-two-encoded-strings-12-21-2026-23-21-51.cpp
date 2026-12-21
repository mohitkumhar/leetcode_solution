class Solution {
public:
    bool possiblyEquals(string s1, string s2) {
        vector failed(s1.size() + 1, vector<bitset<2000>>(s2.size() + 1));  // states that lead nowhere

        auto anyNumber = [](const string& s, int i, auto&& next) {  // tries every number that starts at i
            for (int v = 0; isdigit(s[i]);) {
                v = v * 10 + s[i++] - '0';
                if (next(i, v))
                    return true;
            }
            return false;
        };

        // d > 0: s1 is ahead by d unknown letters, d < 0: s2 is; a string ends with '\0', which is not a digit
        function<bool(int, int, int)> solve = [&](int i, int j, int d) -> bool {
            if (!s1[i] && !s2[j])
                return d == 0;
            if (failed[i][j][d + 1000])
                return false;
            failed[i][j][d + 1000] = true;  // a success ends the whole search, so only failures are met again

            if (isdigit(s1[i]))
                return anyNumber(s1, i, [&](int k, int v) { return solve(k, j, d + v); });
            if (isdigit(s2[j]))
                return anyNumber(s2, j, [&](int k, int v) { return solve(i, k, d - v); });
            if (d < 0)
                return s1[i] && solve(i + 1, j, d + 1);  // a letter of s1 fills an unknown of s2
            if (d > 0)
                return s2[j] && solve(i, j + 1, d - 1);
            return s1[i] == s2[j] && solve(i + 1, j + 1, 0);  // two known letters meet
        };

        return solve(0, 0, 0);
    }
};