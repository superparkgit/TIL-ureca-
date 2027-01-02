def solution(emergency):
    return [1 + sum(other > value for other in emergency) for value in emergency]
