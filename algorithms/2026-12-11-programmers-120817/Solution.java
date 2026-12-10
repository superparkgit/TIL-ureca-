class Solution {
    public double solution(int[] numbers) {
        int total = 0;
        for (int value : numbers) {
            total += value;
        }
        return (double) total / numbers.length;
    }
}
