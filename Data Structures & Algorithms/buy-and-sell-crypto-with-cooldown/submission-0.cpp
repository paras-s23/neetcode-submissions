
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n = prices.size();

        // dp[i][0] = maximum profit when we can buy
        // dp[i][1] = maximum profit when we are holding

        vector<vector<int>> dp(n + 2, vector<int>(2, 0));

        // Work backwards
        for (int i = n - 1; i >= 0; i--) {

            // State 0: Can Buy
            int skip = dp[i + 1][0];
            int buy = -prices[i] + dp[i + 1][1];

            dp[i][0] = max(skip, buy);

            // State 1: Holding
            int hold = dp[i + 1][1];
            int sell = prices[i] + dp[i + 2][0];

            dp[i][1] = max(hold, sell);
        }

        return dp[0][0];
    }
};
