def solution(id_list, report, k):
    answer = []
    #신고한 사람 담기 (유저 id담기)
    listt = {}
    for i in id_list:
        listt[i] = 0
    mail_listt = listt.copy()
    
    #중복제거
    real_report = set(report)
    #print(real_report)
    
    #횟수 세기(신고당한!) 
    for i in real_report:
        call, back = i.split(" ")
        listt[back] += 1 
    
    #메일받는 애들은?!
    for i in real_report:
        call, back = i.split(" ")
        if listt[back] >= k:
            mail_listt[call] += 1 #메일은 신고한사람이 받음!!!!
    return list(mail_listt.values())