class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        static int pos[1000001];
        for (int i = 0; i < (int)nums.size(); i++) {
            pos[nums[i]] = i;
        }
        for (auto& op : operations) {
            int i = pos[op[0]];
            nums[i] = op[1];
            pos[op[1]] = i;
        }
        return nums;
    }
};