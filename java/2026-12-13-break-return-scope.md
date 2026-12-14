# 오늘의 Java·Python 자료 · break와 return의 종료 범위

오늘의 문법 자료다. 중첩 반복은 선택 심화이며 기본 반복문을 이해한 뒤 읽는다.

## 개념·직접 예제

break는 가장 가까운 반복문을 종료하고 return은 함수를 종료한다.

```java
int visited = 0;
for (int value = 1; value <= 5; value++) {
    if (value == 3) {
        break;
    }
    visited++;
}
```

```python
visited = 0
for value in range(1, 6):
    if value == 3:
        break
    visited += 1
```

두 경우 visited는 2다. break 다음의 반복문 바깥 코드는 이어 실행된다. return을 대신 쓰면 함수의 남은 코드도 실행하지 않는다.

## 핵심 질문

if가 반복문 안에 있을 때 break는 if만 끝낼까? break를 반복문 밖에서 쓸 수 있을까?

## 짧은 연습·복습

종료 값을 4로 바꾸면 visited가 얼마인지 먼저 예상한다. return의 위치를 함수 시작·반복 내부·반복 뒤로 옮겼을 때 종료 시점을 설명한다. 예제 로컬 실행과 사용자 연습 완료는 구분한다.
