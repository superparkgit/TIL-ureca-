class Solution {
    public int[] solution(int n) {
        java.util.List<Integer> factors = new java.util.ArrayList<>();
        for (int divisor = 2; divisor * divisor <= n; divisor++) {
            if (n % divisor == 0) {
                factors.add(divisor);
                while (n % divisor == 0) {
                    n /= divisor;
                }
            }
        }
        if (n > 1) {
            factors.add(n);
        }
        return factors.stream().mapToInt(Integer::intValue).toArray();
    }
}
