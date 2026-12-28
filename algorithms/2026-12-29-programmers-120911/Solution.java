class Solution {
    public String solution(String my_string) {
        char[] chars = my_string.toLowerCase(java.util.Locale.ROOT).toCharArray(); java.util.Arrays.sort(chars); return new String(chars);
    }
}
