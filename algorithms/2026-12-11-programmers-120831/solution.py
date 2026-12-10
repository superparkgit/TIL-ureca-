def solution(n):
    answer = 0
    for value in range(2, n + 1, 2):
        answer += value
    return answer
