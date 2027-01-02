def solution(array):
    return sum(str(value).count("7") for value in array)
