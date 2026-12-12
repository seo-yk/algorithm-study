def solution(s):
    temp = list(s)
    left = 0
    right = 0
    
    while temp:
        t = temp.pop()
        
        if right < left:
            return False
        
        if t == ')':
            right += 1
        elif t == '(':
            left += 1
    
    return left == right