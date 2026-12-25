Num = 11
count = 0

for i in range(1,Num + 1,):
    if Num % i ==0:
        count += 1

if count == 2:
    print(Num,"is prime Number")
else:
    print(Num,"is not prime number")