T = int(input())
for _ in range(T):
    N = int(input())
    if N == 0:
        print("haha good one")
    elif N > 180:
        print("canceled")
    else:
        print("berkeley" * (N // 10) + "time")
