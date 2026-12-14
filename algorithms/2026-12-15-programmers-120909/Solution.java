class Solution {
    public int solution(int n) {
        for(int value=1;
        value*value<=n;
        value++){if(value*value==n){return 1;
        }} return 2;
        
    }
}
