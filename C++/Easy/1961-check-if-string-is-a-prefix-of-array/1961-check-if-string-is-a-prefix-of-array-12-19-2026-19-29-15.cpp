class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        string currWord = "";

        for (string word : words) {
            currWord += word;

            if (currWord == s)
                return true;
        }
        return false;
    }
};