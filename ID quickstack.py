T = int(input())
for _ in range(T):
    N, M = map(int, input().split())
    player = input().split()
    chest = input().split()

    all_items = player + chest

   
    from collections import Counter
    count = Counter(all_items)

    output = []
    for item in sorted(count.keys()): 
        output.extend([item] * count[item])

    print(" ".join(output))
