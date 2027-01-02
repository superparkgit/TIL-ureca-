def solution(s):
    total = 0
    previous = 0
    for token in s.split():
        if token == "Z":
            total -= previous
            previous = 0
        else:
            previous = int(token)
            total += previous
    return total
