def solution(numbers):
    values = sorted(numbers)
    return values[-1] * values[-2]
