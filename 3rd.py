num = 4578989776999

while num > 9:          
    digit_sum = 0
    while num > 0:
        digit_sum += num % 10
        num //= 10
    num = digit_sum

print(num)