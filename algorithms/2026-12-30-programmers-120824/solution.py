def solution(num_list):
    even = sum(value % 2 == 0 for value in num_list)
    return [even, len(num_list) - even]
