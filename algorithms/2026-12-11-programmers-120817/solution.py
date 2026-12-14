def solution(numbers):
    total = 0
    for value in numbers:
        total += value
    return total / len(numbers)
