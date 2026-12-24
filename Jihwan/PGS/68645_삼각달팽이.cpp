#include <bits/stdc++.h>

using namespace std;

vector<int> solution(int n) {
    int k = n;
    vector<int> answer;
    vector<vector<int>> t(n,vector<int>(n, 0));
    int cnt = 1, sx = 0, sy = 0;
    while(n > 0) {
        for(int i = sy; i < sy + n; i++) {
            t[i][sx] = cnt++;
        }
        for(int i = sx+1; i < sx + n; i++) {
            t[sy + n-1][i] = cnt++;
        }
        for(int i = sy + n-2, j = sx + n - 2; i > sy && j > sx; i--, j--) {
            t[i][j] = cnt++;
        }
        sy += 2;
        sx += 1;
        n -= 3;
        
        
    }
    
    for(int i = 0; i < k; i++) {
        for(int j = 0; j < k; j++) {
            if(t[i][j] > 0) answer.push_back(t[i][j]);
            else break;
        }    
    }
    
    return answer;
}
