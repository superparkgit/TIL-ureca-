# 편지 · Java·Python AI 참고 자료

- 작성일: 2026-12-12
- [공식 문제](https://school.programmers.co.kr/learn/courses/30/lessons/120898)
- 직접 요약: 문자열을 정해진 글자 폭으로 쓸 때 필요한 전체 가로 길이를 반환한다.
- AI 작성 자료다. 사용자의 직접 풀이 완료와 구분한다.
- 검증: Java 컴파일·실행 및 Python 실행 각 6개, 총 12개 대표·경계 입력 로컬 테스트 완료. 온라인 채점 미확인.

<details>
<summary>직접 풀이 후 펼치는 참고 설명</summary>

## 아이디어·복잡도

공백을 포함한 문자열 길이에 글자 폭 2를 곱한다. 허용 입력은 영문·기호·공백이라 Java UTF-16 길이와 Python 문자열 길이를 이 문제에서 같은 글자 수로 사용할 수 있다. Java String.length()와 Python 내장 str의 len은 길이를 저장하므로 이 계산은 시간 O(1), 추가 공간 O(1)이다. 일반 유니코드의 눈에 보이는 글자 수와는 구분한다.

[Java 코드](Solution.java) · [Python 코드](solution.py)

## 학습 포인트·핵심 질문

받은 입력을 다시 빈 배열로 덮어쓰지 않는다. 값을 더하는 누적과 개수를 세는 누적은 어떻게 다를까? 배열의 길이와 문자열의 길이는 Java에서 어떤 문법 차이가 있을까?

## 짧은 연습·복습

자료를 보지 않고 각 언어로 다시 작성한다. 최소 길이·최대 길이·같은 값·0 또는 공백 포함 입력을 먼저 예상하고 실행한다. 직접 수행 완료는 미확인이다.

## 로컬 테스트 기록

- 입력 `('happy birthday!',)` → 예상 결과 `30`: Java·Python 일치
- 입력 `('I love you~',)` → 예상 결과 `22`: Java·Python 일치
- 입력 `('A',)` → 예상 결과 `2`: Java·Python 일치
- 입력 `(' ',)` → 예상 결과 `2`: Java·Python 일치
- 입력 `('a b!',)` → 예상 결과 `8`: Java·Python 일치
- 입력 `('AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA',)` → 예상 결과 `100`: Java·Python 일치

</details>
