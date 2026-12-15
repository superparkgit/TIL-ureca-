# 문자 반복 출력하기 · AI 참고 자료

- [공식 문제](https://school.programmers.co.kr/learn/courses/30/lessons/120825)
- AI 작성 코드. 사용자 완료와 구분한다. 로컬 테스트 완료·온라인 채점 미확인.

<details>
<summary>직접 풀이 후 확인</summary>

각 문자를 지정한 횟수만큼 반복한 문자열을 반환한다.

시간·결과 공간 O(mn). 원래 문자열 순서를 유지하며 각 문자를 반복한다.

[Java](Solution.java) · [Python](solution.py)

검증: Java 컴파일·실행과 Python 실행 각각 6개 통과.

- 입력 ('hello', 3) → hhheeellllllooo
- 입력 ('a', 2) → aa
- 입력 ('ab', 2) → aabb
- 입력 (' ', 3) →    
- 입력 ('Aa', 2) → AAaa
- 입력 ('ab', 5) → aaaaabbbbb

핵심 질문: 반복의 종료 조건과 초기값이 왜 중요할까?

복습 과제: 최소·최대 입력의 상태를 손으로 추적한 뒤 자료 없이 다시 작성한다. 사용자 수행은 미확인.

</details>
