n = int(input())

start=1
end=2000000001
if 1<=start and n<=end:
    n=str(n)
    if n == n[::-1]:
        print("YES")
    else:
        print("NO")
else:
    print("error")
    
