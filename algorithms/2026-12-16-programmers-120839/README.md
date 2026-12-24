# 가위 바위 보 · AI 참고 자료

- [공식 문제](https://school.programmers.co.kr/learn/courses/30/lessons/120839)
- AI 작성 코드. 사용자 완료와 구분한다. 로컬 테스트 완료·온라인 채점 미확인.

<details>
<summary>직접 풀이 후 확인</summary>

주어진 승부 기록에 대응하는 결과 문자열을 반환한다.

시간 O(m), 추가 공간 O(m). 문자별 대응 관계를 적용한다.

[Java](Solution.java) · [Python](solution.py)

검증: Java 컴파일·실행과 Python 실행 각각 6개 통과.

- 입력 2 → 0
- 입력 205 → 052
- 입력 0 → 5
- 입력 5 → 2
- 입력 222 → 000
- 입력 025 → 502

핵심 질문: 반복의 종료 조건과 초기값이 왜 중요할까?

복습 과제: 최소·최대 입력의 상태를 손으로 추적한 뒤 자료 없이 다시 작성한다. 사용자 수행은 미확인.

</details>
