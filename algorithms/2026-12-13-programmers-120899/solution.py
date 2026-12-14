def solution(array):
    max_value = array[0]
    max_index = 0
    for index in range(1, len(array)):
        if array[index] > max_value:
            max_value = array[index]
            max_index = index
    return [max_value, max_index]
