def solution(price):
    rate = 80 if price >= 500000 else 90 if price >= 300000 else 95 if price >= 100000 else 100
    return price * rate // 100
