class Solution { public int solution(int[] sides){int max=0,total=0;for(int value:sides){total+=value;if(value>max){max=value;}}return total-max>max?1:2;}}
