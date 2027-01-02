class Solution {
    public int solution(int n) {
        int pizzas = 1; while ((pizzas * 6) % n != 0) { pizzas++; } return pizzas;
    }
}
