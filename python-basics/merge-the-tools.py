# Merge the Tools!
def merge_the_tools(string, k):
    for i in range(0, len(string), k):
        chunk = string[i:i + k]
        seen = []
        for char in chunk:
            if char not in seen:
                seen.append(char)
        print("".join(seen))


if __name__ == "__main__":
    string, k = input(), int(input())
    merge_the_tools(string, k)
