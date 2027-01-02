class Solution { public int solution(int n){int answer=0;for(int value=4;value<=n;value++){for(int divisor=2;divisor*divisor<=value;divisor++){if(value%divisor==0){answer++;break;}}}return answer;}}
