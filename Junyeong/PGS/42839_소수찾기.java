import java.util.*;
class Solution {
    private Set<Integer> set = new HashSet<>();
    private boolean[] visited = new boolean[8];

    public int solution(String numbers) {
        int answer = 0;

        dfs(numbers,"");
        for(int n : set) {
            if(isPrime(n)) answer++;
        }
        return answer;
    }

    private void dfs(String numbers, String cur) {
       if(!cur.isEmpty()) set.add(Integer.parseInt(cur));

        for(int i = 0; i<numbers.length(); i++) {
            if(visited[i]) continue;
            visited[i] = true;
            dfs(numbers, cur + numbers.charAt(i));
            visited[i] = false;
        }
    }

    private boolean isPrime(int num) {
       if(num < 2) return false;
       for(int i = 2; i * i <=num; i++) {
           if(num % i == 0) return false;
       }
        return true;
    }
}
