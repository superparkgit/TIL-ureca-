def solution(n):
    value = 1
    while value * value <= n:
        if value * value == n:
            return 1
        value += 1
    return 2
