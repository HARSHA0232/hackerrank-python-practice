# Lists
n = int(input())
result = []

for _ in range(n):
    command, *args = input().split()
    values = list(map(int, args))
    if command == "insert":
        result.insert(values[0], values[1])
    elif command == "print":
        print(result)
    elif command == "remove":
        result.remove(values[0])
    elif command == "append":
        result.append(values[0])
    elif command == "sort":
        result.sort()
    elif command == "pop":
        result.pop()
    elif command == "reverse":
        result.reverse()
