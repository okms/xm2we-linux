import sys, os, time
sys.path.insert(0,'.')
from xm2 import query, hx
fd = os.open('/dev/hidraw9', os.O_RDWR | os.O_NONBLOCK)
for i in range(6):
    for d in query(fd, 0x04):
        print(f'{time.strftime("%H:%M:%S")}  {hx(d)}   state={d[5]}  value={d[6]} ({d[6]}%)')
    time.sleep(1.5)
