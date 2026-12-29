# Day 8: Dictionaries and Maps
import sys

data = sys.stdin.read().strip().splitlines()
if not data:
    raise SystemExit
n = int(data[0])
phone_book = {}
for line in data[1:1 + n]:
    name, number = line.split()
    phone_book[name] = number

for name in data[1 + n:]:
    name = name.strip()
    if name in phone_book:
        print(f"{name}={phone_book[name]}")
    else:
        print("Not found")
