# 합성수 찾기 · AI 참고 자료

- [공식 문제](https://school.programmers.co.kr/learn/courses/30/lessons/120846)
- AI 작성. 사용자 완료와 구분. Java·Python 각 6개 로컬 테스트 완료, 온라인 미확인.

<details>
<summary>직접 풀이 후 확인</summary>

주어진 범위의 합성수 개수를 반환한다.

1과 자신 외의 약수가 있으면 합성수다. Java 시간 O(n√n), Python O(n²), 추가 공간 O(1).

[Java](Solution.java) · [Python](solution.py)

- 입력 1 → 예상·실제 0 일치
- 입력 3 → 예상·실제 0 일치
- 입력 4 → 예상·실제 1 일치
- 입력 10 → 예상·실제 5 일치
- 입력 15 → 예상·실제 8 일치
- 입력 100 → 예상·실제 74 일치

핵심 질문: 경계값과 같은 값이 반복될 때도 동작하는가?

복습 과제: 변수의 상태를 손으로 적고 자료 없이 다시 작성한다. 직접 수행 미확인.

</details>
