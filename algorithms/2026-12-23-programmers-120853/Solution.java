class Solution {
    public int solution(String s) {
        int sum = 0;
        int previous = 0;
        for (String token : s.split(" ")) {
            if (token.equals("Z")) {
                sum -= previous;
                previous = 0;
            } else {
                previous = Integer.parseInt(token);
                sum += previous;
            }
        }
        return sum;
    }
}
