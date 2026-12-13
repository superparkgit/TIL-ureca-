# 오늘의 Java·Python 자료 · 빈 배열과 리스트, 길이와 반복

사용자의 문법 질문을 정리한 학습 자료다. 문제 정답 대신 별도 예제를 쓴다.

## 개념·직접 예제

```java
int[] empty = {};
int[] values = new int[3];
values[0] = 7;
int size = values.length;
int total = 0;
for (int value : values) {
    total += value;
}
```

empty는 길이 0, values는 [7,0,0], size는 3, total은 7이다. 배열 길이는 생성 후 바뀌지 않는다. int[] = 0은 변수 이름이 없고 배열에 정수 하나를 저장하려 하므로 잘못된 선언이다.

```python
values = []
values.append(7)
size = len(values)
total = 0
for value in values:
    total += value
```

Python []는 빈 리스트, {}는 빈 딕셔너리다. 매개변수로 받은 목록은 이미 값이 있으므로 다시 빈 목록을 대입할 필요가 없다. Java 문자열 길이는 text.length(), 배열은 values.length다.

## 핵심 질문

int[] empty={} 뒤에 empty[0]=7을 실행하면 왜 범위 오류일까? 합계 초기화를 반복문 안에 두면 무엇이 달라질까?

## 연습·복습

Java에 2칸 배열을 만들고 두 번째 칸에 8을 저장한다. Python 빈 리스트에 8을 추가한다. 각각 길이와 첫 값·마지막 값을 적는다. 예제 실행은 로컬 확인하고 사용자 연습 완료는 별도로 보고받는다.
