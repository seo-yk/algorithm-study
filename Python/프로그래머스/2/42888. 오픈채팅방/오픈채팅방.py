from collections import defaultdict
def solution(record):
    # Leave, uid, name
    # Enter, Leave, Change
    
    user = defaultdict(str)
    history = []
    for r in record:
        user_record = r.split(' ')
        if user_record[0] != 'Leave' and len(user_record) == 3:
            user[user_record[1]] = user_record[2]
            
        if user_record[0] != 'Change':
            history.append((user_record[1], user_record[0]))
    
    result = []
    for h in history:
        uid, status = h
        
        if status == 'Leave':
            result.append(user[uid]+"님이 나갔습니다.")
        else:
            result.append(user[uid]+"님이 들어왔습니다.")
        
    return result