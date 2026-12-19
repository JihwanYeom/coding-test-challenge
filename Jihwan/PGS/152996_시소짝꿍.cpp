#include <bits/stdc++.h>

using namespace std;


long long solution(vector<int> weights) {
    long long answer = 0;
    long long cnt[4001] = {};
    for(int w : weights) {
        cnt[w]++;
    }
    
    for(int i = 100; i <= 1000; i++) {
        answer += cnt[i] * (cnt[i]-1)/2;
        if(i%2 == 0) answer += cnt[i]*cnt[i*3/2];
        answer += cnt[i]*cnt[i*2];
        if(i%3 == 0) answer += cnt[i]*cnt[i*4/3];
    }
    
    return answer;
}
