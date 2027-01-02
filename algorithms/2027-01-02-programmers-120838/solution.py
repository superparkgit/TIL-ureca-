def solution(letter):
    codes = ['.-', '-...', '-.-.', '-..', '.', '..-.', '--.', '....', '..', '.---', '-.-', '.-..', '--', '-.', '---', '.--.', '--.-', '.-.', '...', '-', '..-', '...-', '.--', '-..-', '-.--', '--..']
    table = dict(zip(codes, "abcdefghijklmnopqrstuvwxyz"))
    return "".join(table[token] for token in letter.split())
