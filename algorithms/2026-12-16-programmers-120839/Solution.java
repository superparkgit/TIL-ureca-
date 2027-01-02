class Solution {
    public String solution(String rsp) {
        StringBuilder answer=new StringBuilder();
         for(int i=0;
        i<rsp.length();
        i++){char c=rsp.charAt(i);
        answer.append((char)(c==50?48:c==48?53:50));
        } return answer.toString();
        
    }
}
