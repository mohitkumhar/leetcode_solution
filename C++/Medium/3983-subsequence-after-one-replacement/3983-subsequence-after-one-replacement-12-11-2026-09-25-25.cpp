class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int n1 = s.size(), n2 = t.size();
        int i = -1, j = -1;
        if (n1 > n2)
            return false;
        for (char ch : s) {
            while (j + 1 < n2 && t[j + 1] != ch)
                j++;
            j = min(i + 1, j + 1);
            while (i + 1 < n2 && t[i + 1] != ch)
                i++;
            i++;
            if (j >= n2)
                return false;
        }
        return true;
    }
};