import sys, os
sys.path.insert(0, '.')
from hidtool import get_feature, hx

for dev in ('/dev/hidraw8', '/dev/hidraw9'):
    print(f'===== {dev} : GET_FEATURE sweep (read-only) =====')
    fd = os.open(dev, os.O_RDWR)
    hits = 0
    for rid in range(0x00, 0x100):
        for size in (65, 33, 17, 9, 8):
            try:
                d = get_feature(fd, rid, size)
            except OSError:
                continue
            body = d[1:]
            if any(body):                      # non-empty payload
                print(f'  id=0x{rid:02x} len={size:3d} -> {hx(d)}')
                hits += 1
            break                              # first size that works wins
    if not hits:
        print('  (no non-zero feature reports)')
    os.close(fd)
