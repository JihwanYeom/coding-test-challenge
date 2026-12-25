#include <bits/stdc++.h>

using namespace std;

int solution(vector<vector<string>> book_time) {
    int answer = 0;
    
    vector<int> cnt(1441, 0);
    for(auto book : book_time) {
        string s = book[0];
        string e = book[1];
        
        int sh = stoi(s.substr(0,2));
        int sm = stoi(s.substr(3,2));
        int eh = stoi(e.substr(0,2));
        int em = stoi(e.substr(3,2));
        
        for(int i = sh*60 + sm; i <= eh*60 + em + 9; i++) {
            cnt[i]++;
        }
    }
    
    for(int i = 0; i <= 1440; i++) {
        answer = max(answer, cnt[i]);
    }
    
    return answer;
}
