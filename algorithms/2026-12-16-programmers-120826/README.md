# 특정 문자 제거하기 · AI 참고 자료

- [공식 문제](https://school.programmers.co.kr/learn/courses/30/lessons/120826)
- AI 작성 코드. 사용자 완료와 구분한다. 로컬 테스트 완료·온라인 채점 미확인.

<details>
<summary>직접 풀이 후 확인</summary>

문자열에서 지정한 문자를 제외한 결과를 반환한다.

시간 O(m), 결과 공간 O(m). 지정된 문자의 모든 출현을 제거한다.

[Java](Solution.java) · [Python](solution.py)

검증: Java 컴파일·실행과 Python 실행 각각 6개 통과.

- 입력 ('abcdef', 'f') → abcde
- 입력 ('BCBdbe', 'B') → Cdbe
- 입력 ('a', 'a') → 
- 입력 ('a', 'b') → a
- 입력 ('aaa', 'a') → 
- 입력 ('a b', ' ') → ab

핵심 질문: 반복의 종료 조건과 초기값이 왜 중요할까?

복습 과제: 최소·최대 입력의 상태를 손으로 추적한 뒤 자료 없이 다시 작성한다. 사용자 수행은 미확인.

</details>
