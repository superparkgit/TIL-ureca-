class Solution {
    public int[] solution(int[] num_list) {
        int[] counts = new int[2]; for (int value : num_list) { if (value % 2 == 0) { counts[0]++; } else { counts[1]++; } } return counts;
    }
}
