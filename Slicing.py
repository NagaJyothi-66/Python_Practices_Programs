word = input()

first = int(input())

second = int(input())

third = int(input())

numbers = [first, second, third]

record = (first, second, third)

# Slice the string, list and tuple

word=word [1:-1]

print("Middle:",word)

first=numbers[:2]

print("First Two:", first)

third=record[::-1]

print("Reversed Tuple:", third)