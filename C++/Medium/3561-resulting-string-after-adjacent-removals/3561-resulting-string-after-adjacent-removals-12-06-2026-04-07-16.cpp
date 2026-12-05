class Solution {
public:
    string resultingString(string s) {
        stack<char> st;

        for (char ch : s) {
            if (!st.empty()) {
                char first = st.top();

                if (abs(first - ch) == 1 || abs(first - ch) == 25) {
                    st.pop();
                    continue;
                }
            }
            st.push(ch);
        }

        string ans = "";

        while (!st.empty()) {
            ans += st.top();
            st.pop();
        }

        reverse(ans.begin(), ans.end());

        return ans;
    }
};