num = int(input())
temp = num
found = False

while temp > 0:
    digit = temp % 10
    if digit % 3 == 0:
        print(f"The last multiple of 3 in {num} is {digit}.")
        found = True
        break
    temp = temp // 10

if not found:
    print(f"No multiple of 3 found in {num}.")