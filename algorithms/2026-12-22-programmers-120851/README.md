# 숨어있는 숫자의 덧셈 (1) · AI 참고 자료

- [공식 문제](https://school.programmers.co.kr/learn/courses/30/lessons/120851)
- AI 작성 코드. 사용자 완료와 구분. Java·Python 각 6개 로컬 테스트 완료, 온라인 미확인.

<details>
<summary>직접 풀이 후 확인</summary>

문자열 속 한 자리 숫자들의 합을 반환한다.

시간 O(m). Java의 toCharArray는 O(m) 임시 공간, Python 생성자 기반 합산은 O(1) 추가 공간. 연속 숫자도 한 자리씩 처리한다.

[Java](Solution.java) · [Python](solution.py)

- 입력 `aAb1B2cC34oOp` → 예상·실제 `10` 일치
- 입력 `1a2b3c4d123` → 예상·실제 `16` 일치
- 입력 `a` → 예상·실제 `0` 일치
- 입력 `9` → 예상·실제 `9` 일치
- 입력 `12` → 예상·실제 `3` 일치
- 입력 `abc123` → 예상·실제 `6` 일치

핵심 질문: 숫자 문자와 정수는 어떻게 다른가? 공백과 반복 문자를 보존해야 하는가?

연습·복습: 작은 입력의 각 문자를 손으로 추적하고 자료 없이 다시 작성한다. 직접 수행은 미확인이다.

</details>
