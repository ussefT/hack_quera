n = int(input())

if n in range(2,200001):
    
    s = 1

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            s += i
            if i != n // i:
                s += n // i

    if n == 2:
        s = 1

    if s == n:
        print("YES")
    else:
        print("NO")

else:
    print("Error")