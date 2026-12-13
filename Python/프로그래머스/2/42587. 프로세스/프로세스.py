from collections import deque
def solution(priorities, location):
    
    q = deque()
    for i in range(len(priorities)):
        q.append((priorities[i], i))
    
    cnt = 0
    while q:
        m, _ = max(q)
        p, i = q.popleft()
        
        if p == m:
            cnt += 1
            if i == location:
                return cnt
        else:
            q.append((p, i))
        
    return cnt