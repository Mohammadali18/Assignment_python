num=1345
ceve=0
codd=0
while (num>0):
    rem=num%10
    if rem%2==0:
        ceve=ceve+1
    else:
        codd=codd+1
    num=num//10
print(ceve)
print(codd)