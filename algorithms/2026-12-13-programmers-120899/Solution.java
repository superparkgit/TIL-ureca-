class Solution {
    public int[] solution(int[] array) {
        int maxValue = array[0];
        int maxIndex = 0;
        for (int index = 1; index < array.length; index++) {
            if (array[index] > maxValue) {
                maxValue = array[index];
                maxIndex = index;
            }
        }
        return new int[]{maxValue, maxIndex};
    }
}
