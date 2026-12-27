class Solution {
    public int[] solution(int n) {
        java.util.List<Integer> result = new java.util.ArrayList<>(); for (int i = 1; i <= n; i++) { if (n % i == 0) { result.add(i); } } return result.stream().mapToInt(Integer::intValue).toArray();
    }
}
