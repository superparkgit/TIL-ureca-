def solution(sides):
    largest = max(sides)
    return 1 if sum(sides) - largest > largest else 2
