T = int(input())
for _ in range(T):
    N = int(input())
    sequence = input().strip()
    
    total = 0
    offer = 1  
    doubledouble = 1  

    for person in sequence:
        if person == 'T':
            total += offer
            offer = 1 
        else: 
            offer *= 2 
            doubledouble = offer  

    print(total)
