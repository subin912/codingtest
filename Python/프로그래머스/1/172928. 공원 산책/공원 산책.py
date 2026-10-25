def solution(park, routes):
    answer = []
    #1. maps 넣기
    n,m = len(park), len(park[0])
    #1-1. 이웃 안찾아도됨
    
    #1-2. visited/dist
    #dist = [[False]*m for _ in range(n)]
    move = {'N':(-1,0), 'S':(1,0), 'W':(0,-1), 'E':(0,1)}
    #3-0.시작위치 s찾기
    for i in range(n):
        for j in range(m):
            if park[i][j] == 'S':
                x, y = i,j
    
    #3-1. 시작점 넣기
    #dist[x][y] = True#적고
    #3-2.
    # 2. 명령 하나씩 따라가기
    for r in routes:
        d, k = r.split() # "E 2" → 'E', '2'
        k = int(k)
        dx, dy = move[d]
        
        #그림자로 먼저가보기 
        nx,ny = x,y
        ok = True
        for _ in range(k):        # 한 칸씩
            nx, ny = nx + dx, ny + dy
            if not (0 <= nx < n and 0 <= ny < m) or park[nx][ny] == 'X':
                ok = False        # 하나라도 막히면 실패
                break

        if ok:                    # 끝까지 괜찮으면 진짜 이동
            x, y = nx, ny

    return [x, y]