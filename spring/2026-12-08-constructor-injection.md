# 오늘의 Spring 학습 자료 · 생성자 주입의 이유

## 개념과 직접 예제

주문 서비스가 가격 계산 기능을 사용한다면 계산 객체는 서비스의 의존성이다. 생성자 주입은 그 객체를 생성자 매개변수로 전달한다. 서비스가 내부에서 의존 객체를 직접 만드는 대신 외부가 연결하므로 다른 계산 구현으로 바꾸어 연습하기 쉽다. Spring은 등록된 빈을 대상으로 이러한 연결을 지원한다.

Java 형태의 개념 예제:

```java
class PriceCalculator {
    int calculate(int amount) { return amount * 100; }
}

class OrderService {
    private final PriceCalculator calculator;

    OrderService(PriceCalculator calculator) {
        this.calculator = calculator;
    }

    int total(int amount) { return calculator.calculate(amount); }
}
```

이 코드는 생성자 주입 원리를 설명하는 일반 Java 예제다. Spring 애플리케이션 실행·컨테이너 통합 검증은 하지 않았다.

## 핵심 질문

의존 객체를 생성자로 받으면 객체가 필요한 의존성을 갖추었는지 언제 확인할 수 있을까? 생성자 주입과 Spring 빈 등록은 같은 개념일까?

## 연습·복습

생성자 호출을 손으로 써보고 amount=3의 반환값을 예상한다. 누가 객체를 만들고, 누가 객체를 사용하는지 구분한다. 의존성·생성자·final 필드를 복습한다. 본인 학습 완료 기록은 아니다.
