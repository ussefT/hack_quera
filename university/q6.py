# عدد اول 

def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True

n = int(input())

if n>=1 and n<=10**5:
    b = sum(int(d) for d in str(abs(n)))

    count = 0
    num = n

    while count < b:
        num += 1
        if is_prime(num):
            count += 1

    print(num)