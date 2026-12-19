#include <bits/stdc++.h>

using namespace std;

int solution(vector<int> sticker)
{
    int answer =0;
    int n = sticker.size();
    int dp[100000][4];
    dp[0][0] = sticker[0];
    dp[0][1] = sticker[0];
    dp[0][2] = 0;
    dp[0][3] = 0;
    dp[1][0] = sticker[0];
    dp[1][1] = sticker[0];
    dp[1][2] = sticker[1];
    dp[1][3] = 0;
    
    for(int i = 2; i < n-1; i++) {
        dp[i][0] = dp[i-1][1] + sticker[i];
        dp[i][1] = max(dp[i-1][0], dp[i-1][1]);
        dp[i][2] = dp[i-1][3] + sticker[i];
        dp[i][3] = max(dp[i-1][2], dp[i-1][3]);
    }
    
    dp[n-1][0] = 0;
    dp[n-1][1] = max(dp[n-2][0], dp[n-2][1]);
    dp[n-1][2] = dp[n-2][3] + sticker[n-1];
    dp[n-1][3] = max(dp[n-2][2], dp[n-2][3]);
    
    answer = max(max(dp[n-1][0], dp[n-1][1]), max(dp[n-1][2], dp[n-1][3]));
    
    return answer;
}
