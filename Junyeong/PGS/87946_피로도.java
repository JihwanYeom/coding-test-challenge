import java.util.*;
class Solution {
    private boolean[] visited = new boolean[8];
    private int answer = 0;

    public int solution(int k, int[][] dungeons) {
        dfs(k, dungeons, 0);
        return answer;
    }

    private void dfs(int energy, int[][] dungeons, int step) {
        answer = Math.max(answer, step);

        for (int i = 0; i < dungeons.length; i++) {
            if (visited[i] || energy < dungeons[i][0]) continue;
            visited[i] = true;
            dfs(energy - dungeons[i][1], dungeons, step + 1);
            visited[i] = false;
        }
    }
}
