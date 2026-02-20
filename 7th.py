num=2342
digit=2
ct=0
while num>0:
    rem=num%10
    if rem==digit:
        ct=ct+1
    num=num //10
print (ct)