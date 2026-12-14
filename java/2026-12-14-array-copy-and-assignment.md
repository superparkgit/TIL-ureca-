# 오늘의 Java·Python 문법 자료 · 배열 대입과 복사

문제 정답 대신 별도 숫자 예제로 작성한 오늘 자료다.

## 개념·직접 예제

```java
int[] original = {3, 6};
int[] alias = original;
int[] copied = original.clone();
alias[0] = 8;
copied[1] = 9;
```

original과 alias는 [8,6], copied는 [3,9]다. 배열 변수 대입은 원소 복사를 만들지 않는다.

```python
original = [3, 6]
alias = original
copied = original.copy()
alias[0] = 8
copied[1] = 9
```

같은 결과다. 위 복사는 정수 원소를 가진 1차원 목록 예제다. 중첩 목록에서는 내부 객체가 공유될 수 있으므로 깊은 복사와 구분한다.

## 핵심 질문

alias를 수정할 때 원본이 바뀌는 이유는? 함수가 받은 배열을 변경할지 새 배열을 만들지 어디에 설명해야 할까?

## 연습·복습

복사하기 전에 원본의 두 번째 값을 바꾸는 경우 결과를 먼저 예상한다. 코드 작성 뒤 확인하되 사용자 수행 완료로 자동 표시하지 않는다. 문서 예제는 로컬 실행 검증한다.
