class Solution {
    public int solution(int n) {
        int answer = 0;
        for (int value = 2; value <= n; value += 2) {
            answer += value;
        }
        return answer;
    }
}
