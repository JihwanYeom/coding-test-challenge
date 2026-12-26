#include <bits/stdc++.h>

using namespace std;

int gcd(int a, int b) {
    if(b == 0) return a;
    return gcd(b, a%b);
}

int solution(vector<int> arrayA, vector<int> arrayB) {
    int answer = 0;
    
    int ma = arrayA[0];
    int mb = arrayB[0];
    vector<int> a, b;
    
    
    for(int i = 1; i < arrayA.size(); i++) {
        ma = gcd(ma, arrayA[i]);
        mb = gcd(mb, arrayB[i]);
    }
    for(int i = ma; i >= 1; i--) {
        if(ma % i == 0) a.push_back(i);
    }
    for(int i = mb; i >= 1; i--) {
        if(mb % i == 0) b.push_back(i);
    }
    
    for(auto e : a) {
        cout << e << ' ';
    }
    cout << '\n';
    for(auto e : b) {
        cout << e << ' ';
    }
    cout << '\n';
    
    for(int i = 0; i < a.size(); i++) {
        bool divisable = false;
        for(int j = 0; j < arrayB.size(); j++) {
            if(arrayB[j]%a[i] == 0) {
                divisable = true;
                break;
            }
        }
        if(!divisable) {
            answer = a[i];
            break;
        }
    }
    for(int i = 0; i < b.size(); i++) {
        bool divisable = false;
        for(int j = 0; j < arrayA.size(); j++) {
            if(arrayA[j]%b[i] == 0) {
                divisable = true;
                break;
            }
        }
        if(!divisable) {
            answer = max(answer, b[i]);
            break;
        }
    }
    
    
    return answer;
}
