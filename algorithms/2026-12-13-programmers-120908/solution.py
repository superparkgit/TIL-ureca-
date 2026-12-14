def solution(str1, str2):
    for start in range(len(str1) - len(str2) + 1):
        matches = True
        for offset in range(len(str2)):
            if str1[start + offset] != str2[offset]:
                matches = False
                break
        if matches:
            return 1
    return 2
