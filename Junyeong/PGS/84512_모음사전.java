class Solution {
    private String moem = "AEIOU";
    private int answer = 0;
    private boolean found = false;

    public int solution(String word) {
        dfs(word, "");
        return answer;
    }

    private void dfs(String word, String cur) {
        if (cur.equals(word)) {
            found = true;
            return;
        }
        if (cur.length() == 5) return;

        for (char c : moem.toCharArray()) {
            answer++;
            dfs(word, cur + c);
            if (found) return;
        }
    }
}
