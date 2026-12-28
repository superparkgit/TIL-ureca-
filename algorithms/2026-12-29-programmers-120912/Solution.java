class Solution {
    public int solution(int[] array) {
        int count = 0; for (int value : array) { for (char c : String.valueOf(value).toCharArray()) { if (c == 55) { count++; } } } return count;
    }
}
