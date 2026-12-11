import math
from collections import defaultdict 

def solution(fees, records):
    # 기본시간, 기본요금, 단위시간, 단위요금
    # 시각, 차량번호, 내역
    # 차량번호가 작은 것부터 주차요금을 return
    
    dt, dp, at, ap = fees
    
    def to_min(time):
        if len(time) == 5:
            hour, min = time.split(':')
            return int(hour) * 60 + int(min)
    
    parking_lot = {} # 입차시간
    total_time = {} # 누적시간
    
    for record in records:
        time, num, status = record.split(' ')
        
        if status == 'IN':
            parking_lot[num] = to_min(time)
        else:
            period = to_min(time) - parking_lot.pop(num)
            if num in total_time:
                total_time[num] += period
            else:
                total_time[num] = period
                
    for num, in_time in parking_lot.items():
        if num in total_time:
            total_time[num] += to_min('23:59') - in_time
        else:
            total_time[num] = to_min('23:59') - in_time
    answer = []
    for num, time in dict(sorted(total_time.items())).items():
        amount = dp
        if time > dt:
            amount += math.ceil((time - dt) / at) * ap
        
        answer.append(amount)
        
    return answer