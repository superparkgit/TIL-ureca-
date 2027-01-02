class Solution {
    public int[] solution(int[] emergency) {
        int[] ranks = new int[emergency.length]; for (int i = 0; i < emergency.length; i++) { ranks[i] = 1; for (int value : emergency) { if (value > emergency[i]) { ranks[i]++; } } } return ranks;
    }
}
