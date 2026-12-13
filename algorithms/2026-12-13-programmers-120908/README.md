# 문자열안에 문자열 · Java·Python AI 참고 자료

- 작성일: 2026-12-13
- [공식 문제](https://school.programmers.co.kr/learn/courses/30/lessons/120908)
- 직접 요약: 두 문자열의 포함 관계에 따라 지정된 결과를 반환한다.
- AI 참고 코드다. 사용자 직접 풀이 완료로 집계하지 않는다.
- 검증: Java 컴파일·실행 및 Python 실행 각 6개 대표·경계 입력 로컬 테스트 완료. 온라인 채점 미확인.

<details>
<summary>직접 풀이 후 펼치는 참고 설명</summary>

## 아이디어·복잡도

각 시작 위치에서 문자를 순서대로 비교한다. 불일치하면 내부 반복만 중단한다. 검색 문자열이 더 길면 시작 위치가 없어 2를 반환한다. 시간 O(a×b), 추가 공간 O(1), a·b는 두 문자열 길이. 허용 문자는 영문과 숫자다. 문자열 내장 포함 함수로도 작성할 수 있지만 이 참고 예제는 비교 과정을 명시한다.

[Java](Solution.java) · [Python](solution.py)

## 학습 포인트·핵심 질문

값과 위치를 구분하고 종료 경계를 확인한다. 입력을 정렬하거나 바꾸면 요구한 결과에 어떤 영향이 있을까?

## 짧은 연습·복습

작은 입력에서 방문한 위치와 결과를 표로 적는다. 코드를 보지 않고 두 언어로 다시 작성한다. 최소·최대 길이와 마지막 위치를 검산한다. 직접 수행 완료는 미확인이다.

## 로컬 검증 입력·예상 결과

- `('abc123', 'c12')` → `1`: 양 언어 일치
- `('abc', 'abcd')` → `2`: 양 언어 일치
- `('Abc', 'abc')` → `2`: 양 언어 일치
- `('x', 'x')` → `1`: 양 언어 일치
- `('aaaaab', 'aab')` → `1`: 양 언어 일치
- `('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb')` → `2`: 양 언어 일치

</details>
