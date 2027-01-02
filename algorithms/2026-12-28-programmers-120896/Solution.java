class Solution {
    public String solution(String s) {
        int[] counts = new int[26]; for (char c : s.toCharArray()) { counts[c - 97]++; } StringBuilder result = new StringBuilder(); for (int i = 0; i < 26; i++) { if (counts[i] == 1) { result.append((char)(i + 97)); } } return result.toString();
    }
}
