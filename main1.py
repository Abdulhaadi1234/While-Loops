n = int(input("enter a number "))
sum = 0
temp = n
while n > 0:
    digit = n % 10
    sum = sum + digit**3
    n = n // 10
if sum == temp:
    print("number is an amstrong number ")
else:
    print("number is not an amstrong number ")