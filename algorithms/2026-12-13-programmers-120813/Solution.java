class Solution {
    public int[] solution(int n) {
        int[] answer = new int[(n + 1) / 2];
        int index = 0;
        for (int value = 1; value <= n; value += 2) {
            answer[index] = value;
            index++;
        }
        return answer;
    }
}
