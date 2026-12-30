#include <bits/stdc++.h>
#define INF 1000000

using namespace std;

int solution(int N, vector<vector<int> > road, int K) {
    int answer = 0;
    vector<vector<int>> dist(N+1, vector<int>(N+1, INF));
    
    for(auto e : road) {
        dist[e[0]][e[1]] = min(dist[e[0]][e[1]], e[2]);
        dist[e[1]][e[0]] = min(dist[e[1]][e[0]], e[2]);
    }
    
    for(int i = 1; i <= N; i++) {
        dist[i][i] = 0;
    }
    
    for(int k = 1; k <= N; k++) {
        for(int i = 1; i <= N; i++) {
            for(int j = 1; j <= N; j++) {
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]); 
            }
        }
    }
    
    for(int i = 1; i <= N; i++) {
        if(dist[1][i] <= K) answer++;
    }

    return answer;
}
