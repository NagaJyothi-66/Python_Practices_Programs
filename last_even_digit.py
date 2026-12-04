num=int(input())
temp=abs(num)
last_even=None
if temp==0:
    last_even=0
while temp>0:
    digit=temp%10
    if digit%2==0:
        last_even=digit
        break
    temp//=10
if last_even is not None:
    print (f"The last even digit in {num} is {last_even}.")

else:
    print("No even digit found.") 