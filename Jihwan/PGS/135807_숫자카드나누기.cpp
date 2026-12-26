#include <bits/stdc++.h>

using namespace std;

int gcd(int a, int b) {
    if(b == 0) return a;
    return gcd(b, a%b);
}

int check(vector<int> v, int g, int ans) {
    for(auto e : v) {
        if(e%g == 0) return ans;
    }
    return max(ans, g);
}

int solution(vector<int> arrayA, vector<int> arrayB) {
    int answer = 0;
    int gcdA = arrayA[0];
    int gcdB = arrayB[0];
    
    for(int i = 1; i < arrayA.size(); i++) {
        gcdA = gcd(gcdA, arrayA[i]);
        gcdB = gcd(gcdB, arrayB[i]);
    }
    
    answer = check(arrayA, gcdB, answer);
    answer = check(arrayB, gcdA, answer);
    
    return answer;
}
