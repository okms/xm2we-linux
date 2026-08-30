import sys, os, time
sys.path.insert(0, '.')
from hidtool import get_feature, hx
fd = os.open('/dev/hidraw9', os.O_RDWR)
prev = None
for i in range(12):
    d = get_feature(fd, 0x06, 8)
    tag = '' if d == prev else '  <-- CHANGED'
    print(f'{time.strftime("%H:%M:%S")}  {hx(d)}{tag}')
    prev = d
    time.sleep(1)
