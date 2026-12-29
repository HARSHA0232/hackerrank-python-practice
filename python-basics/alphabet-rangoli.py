# Alphabet Rangoli
def print_rangoli(size):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    lines = []
    for i in range(size):
        letters = alphabet[size - 1:i:-1] + alphabet[i:size]
        line = "-".join(letters)
        lines.append(line.center(4 * size - 3, "-"))
    print("\n".join(lines[::-1] + lines[1:]))


if __name__ == "__main__":
    n = int(input())
    print_rangoli(n)
