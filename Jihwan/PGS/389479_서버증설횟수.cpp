#include <bits/stdc++.h>

using namespace std;

int solution(vector<int> players, int m, int k) {
    int answer = 0;
    queue<int> q;
    for(int i = 0; i < players.size(); i++) {
        while(!q.empty() && i-q.front() >= k) {
            q.pop();
        }
        
        int cnt = players[i]/m - q.size();
        if(cnt > 0) answer += cnt;
        for(int j = 0; j < cnt; j++) {
            q.push(i);
        }
    }
    return answer;
    
}
