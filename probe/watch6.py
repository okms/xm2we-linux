import sys, os, time
sys.path.insert(0,'.')
from hidtool import get_feature, hx
fd = os.open('/dev/hidraw9', os.O_RDWR)
prev = None; t0 = time.time()
while time.time() - t0 < 120:
    try:
        d = get_feature(fd, 0x06, 9)
    except OSError as e:
        d = f'ERR {e}'.encode()
    if d != prev:
        print(f'{time.time()-t0:6.1f}s  {hx(d) if isinstance(d,bytes) else d}', flush=True)
        prev = d
    time.sleep(0.25)
print('--- capture window ended ---', flush=True)
