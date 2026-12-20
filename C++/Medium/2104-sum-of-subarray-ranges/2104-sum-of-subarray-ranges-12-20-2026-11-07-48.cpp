class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        long long count = 0;
        int n = nums.size();

        for (int i = 0; i < n; i++) {
            int maxVal = INT_MIN;
            int minVal = INT_MAX;

            for (int j = i; j < n; j++) {
                maxVal = max(maxVal, nums[j]);
                minVal = min(minVal, nums[j]);

                count += static_cast<long long>(maxVal) - minVal;
            }
        }
        return count;
    }
};