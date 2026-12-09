class Solution {
public:
    bool matchReplacement(string s, string sub,
                          vector<vector<char>>& mappings) {
        unordered_map<char, unordered_set<char>> counter;

        for (auto maping : mappings) {
            counter[maping[0]].insert(maping[1]);
        }

        int m = s.size();
        int n = sub.size();

        for (int i = 0; i <= m - n; i++) {
            bool found = true;

            for (int j = 0; j < n; j++) {

                if (s[i + j] == sub[j]) {
                    continue;
                } else {

                    if (counter[sub[j]].find(s[i + j]) ==
                        counter[sub[j]].end()) {
                        found = false;
                        break;
                    }
                }
            }
            if (found)
                return true;
        }
        return false;
    }
};