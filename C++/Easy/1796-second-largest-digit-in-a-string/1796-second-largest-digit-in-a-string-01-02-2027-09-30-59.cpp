class Solution {
public:
    int secondHighest(string s) {
        int firstLargest = -1;
        int secondLargest = -1;

        for (char ch : s) {
            if (isdigit(static_cast<unsigned char>(ch))) {
                int digit = ch - '0';

                if (digit > firstLargest) {
                    secondLargest = firstLargest;
                    firstLargest = digit;
                } else if (digit > secondLargest && digit != firstLargest) {
                    secondLargest = digit;
                }
            }
        }
        return secondLargest;
    }
};