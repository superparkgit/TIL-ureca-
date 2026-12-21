# 모음 제거 · AI 참고 자료

- [공식 문제](https://school.programmers.co.kr/learn/courses/30/lessons/120849)
- AI 작성 코드. 사용자 완료와 구분. Java·Python 각 6개 로컬 테스트 완료, 온라인 미확인.

<details>
<summary>직접 풀이 후 확인</summary>

문자열에서 모음을 제외한 결과를 반환한다.

시간·결과 공간 O(m). 소문자 모음만 제거하고 공백은 유지한다.

[Java](Solution.java) · [Python](solution.py)

- 입력 `bus` → 예상·실제 `bs` 일치
- 입력 `nice to meet you` → 예상·실제 `nc t mt y` 일치
- 입력 `a` → 예상·실제 `` 일치
- 입력 `bc` → 예상·실제 `bc` 일치
- 입력 ` ` → 예상·실제 ` ` 일치
- 입력 `aeiou` → 예상·실제 `` 일치

핵심 질문: 숫자 문자와 정수는 어떻게 다른가? 공백과 반복 문자를 보존해야 하는가?

연습·복습: 작은 입력의 각 문자를 손으로 추적하고 자료 없이 다시 작성한다. 직접 수행은 미확인이다.

</details>
