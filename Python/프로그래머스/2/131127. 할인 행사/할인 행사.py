def solution(want, number, discount):
    answer = 0
    #일단 저장해 내가 갖고싶은거
    mybag = {}
    for i in range(len(want)):
        mybag[want[i]] = number[i]
    
    #이제 슬라이싱한다
    #print(discount[:10]) #10전까지 즉 0~9 : 10개!
    #10일씩 확인한다
    for i in range(len(discount)-9):
        zipp = discount[i:10+i]
        
        #매 10일마다 원래 장바구니 복사!!! <- 이게어렵네
        check = mybag.copy()
        possible = True
        
        for j in range(10):
            if zipp[j] in check:
                if check[zipp[j]] > 0:
                    check[zipp[j]] -= 1
                else:
                    possible = False
                    break
            else: 
                possible = False
                break
        
        #10개 모두 만족하면?
        if possible:
            answer += 1 # 할인받을 수 있는 날짜 총일 수 
    return answer