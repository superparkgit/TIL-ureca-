def solution(my_string, num1, num2):
    letters = list(my_string)
    letters[num1], letters[num2] = letters[num2], letters[num1]
    return "".join(letters)
