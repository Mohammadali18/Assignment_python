num = 123
num1 = num
rev = 0

while (num1 > 0):
    rem = num1 % 10
    rev = rev * 10 + rem
    num1 = num1 // 10

if rev > num:
    print("greater")
else:
    print("smaller")