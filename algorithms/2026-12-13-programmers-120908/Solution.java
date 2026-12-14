class Solution {
    public int solution(String str1, String str2) {
        for (int start = 0; start <= str1.length() - str2.length(); start++) {
            boolean matches = true;
            for (int offset = 0; offset < str2.length(); offset++) {
                if (str1.charAt(start + offset) != str2.charAt(offset)) {
                    matches = false;
                    break;
                }
            }
            if (matches) {
                return 1;
            }
        }
        return 2;
    }
}
