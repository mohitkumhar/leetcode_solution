class Solution {
public:
    int minDeletion(string s, int k) {
        int n = s.size();

        unordered_map<char, int> count;

        for (int i = 0; i < n; i++) {
            count[s[i]]++;
        }

        vector<int> countValues;
        for (auto& it : count)
            countValues.push_back(it.second);
        sort(countValues.begin(), countValues.end(), greater<>());

        int result = 0;
        for (int i = 0; i < countValues.size(); i++) {
            if (i >= k)
                result += countValues[i];
        }
        return result;
    }
};