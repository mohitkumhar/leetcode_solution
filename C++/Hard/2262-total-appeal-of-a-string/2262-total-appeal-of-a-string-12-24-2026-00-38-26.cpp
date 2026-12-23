class Solution {
public:
    long long appealSum(string s) {
        int n = s.size();
        vector<int> lastSeen(26, -1);

        long long result = 0;

        for (int i = 0; i < n; i++) {
            int left = i - lastSeen[s[i] - 'a'];
            int right = n - i;

            result += 1LL * left * right;
            lastSeen[s[i] - 'a'] = i;
        }

        return result;
    }
};