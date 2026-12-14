def solution(array, n):
    answer = 0
    for value in array:
        if value == n:
            answer += 1
    return answer
