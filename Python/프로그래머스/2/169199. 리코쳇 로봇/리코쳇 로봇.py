from collections import deque
def solution(board):
    
    n = len(board)
    m = len(board[0])
    q = deque()
    goal = ()
    visited = [[False for _ in range(m)] for _ in range(n)]
    
    for i in range(n):
        for j in range(m):
            if board[i][j] == 'R':
                q.append((i, j, 0))
                
            if board[i][j] == 'G':
                goal = (i, j)
                
    # 상하좌우
    dx = [0, 0, -1, 1]
    dy = [1, -1, 0, 0]
    
    while q:
        x, y, cnt = q.popleft()
        if (x, y) == goal:
            return cnt
        
        for i in range(4):
            nx, ny = x, y
            
            while 0 <= nx + dx[i] < n and 0 <= ny + dy[i] < m and board[nx + dx[i]][ny + dy[i]] != 'D':
                nx = nx + dx[i]
                ny = ny + dy[i]
            
            if not visited[nx][ny]:
                visited[nx][ny] = True
                q.append((nx, ny, cnt+1))

    return -1