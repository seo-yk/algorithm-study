from collections import defaultdict, Counter
def solution(clothes):
    
    d = defaultdict(int)
    
    for c in clothes:
        name, type = c
        d[type] += 1
        
    comb = 1
    for k, v in d.items():
        comb *= v + 1
        
    return comb-1
        
        
    