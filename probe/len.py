import sys, os, fcntl
sys.path.insert(0,'.')
from hidtool import HIDIOCGFEATURE, hx
fd = os.open('/dev/hidraw9', os.O_RDWR)
for rid in (0x06, 0x08):
    print(f'--- report 0x{rid:02x} ---')
    for size in (4, 8, 9, 16, 17, 33, 65):
        buf = bytearray(size); buf[0] = rid
        try:
            n = fcntl.ioctl(fd, HIDIOCGFEATURE(size), buf, True)
            print(f'  req={size:3d} -> ret={n:3d}  {hx(buf[:max(n,0)])}')
        except OSError as e:
            print(f'  req={size:3d} -> ERROR {e}')
