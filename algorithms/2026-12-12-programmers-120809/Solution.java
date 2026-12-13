class Solution {
    public int[] solution(int[] numbers) {
        int[] answer = new int[numbers.length];
        for (int index = 0; index < numbers.length; index++) {
            answer[index] = numbers[index] * 2;
        }
        return answer;
    }
}
