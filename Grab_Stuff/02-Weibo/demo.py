import time
localtime = time.localtime(float(1709654400))
video_time=time.strftime("%Y-%m-%d_%H%M%S",localtime)
print(video_time)
import datetime
computer_current_time=datetime.datetime.now()
computer_current_time=str(computer_current_time).split(' ')[0].split('-')
a=datetime.datetime(int(computer_current_time[0]),int(computer_current_time[1]),int(computer_current_time[2])+1,0,0,0,0)
now_timestamp=datetime.datetime.timestamp(a)
print(now_timestamp)

