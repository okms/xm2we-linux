import os, select, time, sys
fd = os.open('/dev/hidraw9', os.O_RDONLY | os.O_NONBLOCK)
end = time.time() + 12
print('listening on hidraw9 for 12s (vendor input reports)...')
while time.time() < end:
    r, _, _ = select.select([fd], [], [], 0.5)
    if r:
        try:
            d = os.read(fd, 64)
        except BlockingIOError:
            continue
        print(f'{time.strftime("%H:%M:%S")}  len={len(d):2d}  ' + ' '.join(f'{x:02x}' for x in d))
print('done')
