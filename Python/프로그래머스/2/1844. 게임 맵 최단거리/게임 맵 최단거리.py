from collections import deque
def solution(maps):
    
    n = len(maps)
    m = len(maps[0])
    visited = [[False for _ in range(m)] for _ in range(n)]
    
    # 상하좌우
    dx = [0, 0, -1, 1]
    dy = [1, -1, 0, 0]
    
    q = deque()
    q.append((0, 0, 1))
    visited[0][0] = True
    
    while q:
        x, y, cnt = q.popleft()
        if x == n-1 and y == m-1:
            return cnt
        
        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]

            if (nx >= 0 and nx < n) and (ny >= 0 and ny < m):
                if maps[nx][ny] == 1:
                    if not visited[nx][ny]:
                        visited[nx][ny] = True
                        q.append((nx, ny, cnt+1))

    return -1