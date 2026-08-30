import sys, os, select, time
sys.path.insert(0,'.')
from hidtool import set_feature, hx

fd = os.open('/dev/hidraw9', os.O_RDWR | os.O_NONBLOCK)
# drain anything pending
while select.select([fd],[],[],0)[0]:
    try: os.read(fd, 64)
    except OSError: break

cmd = bytes([0x08, 0x03] + [0x00]*15)          # exact vendor handshake, 17 bytes
print('SET_FEATURE ->', hx(cmd))
try:
    set_feature(fd, cmd)
    print('  ok')
except OSError as e:
    print('  ERROR', e); sys.exit(1)

end = time.time() + 3
got = 0
while time.time() < end:
    r,_,_ = select.select([fd],[],[], 0.2)
    if r:
        try: d = os.read(fd, 64)
        except OSError: continue
        print(f'  IN  len={len(d):2d}  {hx(d)}')
        got += 1
print(f'-- {got} input report(s) --')
