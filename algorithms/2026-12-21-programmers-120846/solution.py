def solution(n):
    answer = 0
    for value in range(4, n + 1):
        for divisor in range(2, value):
            if value % divisor == 0:
                answer += 1
                break
    return answer
