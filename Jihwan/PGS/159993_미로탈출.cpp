#include <bits/stdc++.h>

using namespace std;

int bfs(vector<string> maps, int sy, int sx, int ey, int ex) {
    int n = maps.size();
    int m = maps[0].length();
    vector<vector<int>> dist(n, vector<int>(m, 0));
    vector<vector<bool>> visited(n, vector<bool>(m, false));
    int dx[4] = {1, -1, 0, 0};
    int dy[4] = {0, 0, -1, 1};
    queue<pair<int, int>> q;
    
    q.push({sy, sx});
    visited[sy][sx] = true;
    while(!q.empty()) {
        int y = q.front().first;
        int x = q.front().second;
        q.pop();
        for(int i = 0; i < 4; i++) {
            int ny = y + dy[i];
            int nx = x + dx[i];
            if(ny < 0 || nx < 0 || ny > n-1 || nx > m-1) continue;
            if(maps[ny][nx] == 'X' || visited[ny][nx] == true) continue;
            visited[ny][nx] = true;
            dist[ny][nx] = dist[y][x] + 1;
            q.push({ny,nx});
        }
        if(y == ey && x == ex) break;
    }
    
    if(visited[ey][ex] == false) {
        return -1;
    }
    return dist[ey][ex];
}

int solution(vector<string> maps) {
    int answer = 0;
    int sy, sx, ey, ex, ly, lx;
    for(int i = 0; i < maps.size(); i++) {
        for(int j = 0; j < maps[i].length(); j++) {
            if(maps[i][j] == 'S') {
                sy = i; sx = j;
            }
            if(maps[i][j] == 'E') {
                ey = i; ex = j;
            }
            if(maps[i][j] == 'L') {
                ly = i; lx = j;
            }
        }
    }
    int dist1 = bfs(maps, sy, sx, ly, lx);
    int dist2 = bfs(maps, ly, lx, ey, ex);
    
    if(dist1 < 0 || dist2 < 0) answer = -1;
    else answer = dist1 + dist2;
    
    return answer;
}
