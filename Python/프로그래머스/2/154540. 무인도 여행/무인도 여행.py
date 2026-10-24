from collections import deque
def solution(maps):
    answer = [] # 섬마다 합을 담을 곳?
    #1.좌표 넣어주기 
    n,m = len(maps), len(maps[0])
    #1-2. 이웃? x maps있어서 괜찮음
    #2.좌표/dist/visited 방문체크 준비
    visited = [[False]*m for _ in range(n)] # 칠했는지 기록 (처음엔 다 False)
    dx = [-1,1,0,0]
    dy = [0,0,-1,1]
    
    #2-1.지도확인하기
    for i in range(n):
        for j in range(m):
            if maps[i][j] != 'X' and not visited[i][j]:
                #print('새 섬 발견!', i, j)
                #3-1. 시작점 넣어주기. (새섬 만난자리에서 바로 bfs시작)
                visited[i][j] = True #적고
                q = deque([(i,j)]) #넣기
                total = 0  # ① 이 섬 합, 0부터

                #3-2.bfs
                while q:
                    x,y = q.popleft() #3-3.하나씩 빼주기
                    total += int(maps[x][y])  # ② 꺼낸 칸 숫자 더하기
                    #3-4. 상하좌우
                    for d in range(4):
                        nx, ny = x +dx[d], y+dy[d]
                        #3-5.조건
                        if 0<=nx<n and 0<=ny<m and maps[nx][ny] != 'X' and not visited[nx][ny]:
                            visited[nx][ny] = True#적고
                            q.append((nx,ny))#넣기
                answer.append(total)     # ③ 섬 다 칠했으면 합 저장  
    #반환
    if len(answer) == 0:
        return [-1]
    return sorted(answer)